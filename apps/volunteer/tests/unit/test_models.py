"""Volunteer e Subscription: regras do modelo e relações conferidas no banco de teste."""

from datetime import timedelta

from django.contrib.auth.models import AnonymousUser
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.test import RequestFactory, SimpleTestCase, TestCase, tag

from apps.core.tests import T0, ScenarioMixin, case
from apps.organization.models import Event
from apps.user.models import User
from apps.volunteer.models import Subscription, Volunteer
from apps.volunteer.views import MySubscriptions


@tag("unit")
class VolunteerModelTests(SimpleTestCase):
    def test_texto_do_voluntario_e_o_nome_da_conta(self):
        self.assertEqual(str(Volunteer(user=User(name="Clara Almeida"))), "Clara Almeida")

    def test_texto_da_inscricao_junta_evento_e_voluntario(self):
        subscription = Subscription(event=Event(title="Mutirão"), volunteer=Volunteer(user=User(name="Clara")))
        self.assertEqual(str(subscription), "Mutirão - Clara")


@tag("unit")
class SubscriptionQRCodeAvailabilityTests(SimpleTestCase):
    def test_qr_code_exige_check_in_habilitado_e_evento_sem_cancelamento(self):
        for check_in_activated, canceled, expected in (
            (True, False, True),
            (False, False, False),
            (True, True, False),
            (False, True, False),
        ):
            with self.subTest(check_in_activated=check_in_activated, canceled=canceled):
                event = Event(check_in_activated=check_in_activated, canceled=canceled)
                subscription = Subscription(event=event)

                self.assertIs(subscription.can_generate_qr_code, expected)


@tag("unit")
class SubscriptionPersistenceTests(ScenarioMixin, TestCase):
    def subscribe(self, user=None, event=None):
        return Subscription.objects.create(volunteer=(user or self.clara).volunteer, event=event or self.event)

    def test_volunteer_subscribe_event(self):
        """Preserva o teste original com fixtures e nomes dos campos válidos."""
        subscription = Subscription.objects.create(
            volunteer=self.clara.volunteer, event=self.event,
        )
        persisted = Subscription.objects.get(pk=subscription.pk)
        self.assertEqual(persisted.event, self.event)
        self.assertEqual(persisted.volunteer, self.clara.volunteer)

    @case("TC-S1-US31127-duplicidade")
    def test_banco_impede_duplicidade_de_voluntario_no_mesmo_evento(self):
        """Migração da antiga relação Event.participants para Subscription."""
        first = self.subscribe()
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        self.assertEqual(
            list(Subscription.objects.filter(event=self.event).values_list('pk', flat=True)),
            [first.pk],
        )

    def test_inscricao_registra_o_momento_e_comeca_sem_presenca(self):
        subscription = self.subscribe()
        self.assertEqual(subscription.created_at, T0)
        self.assertIsNone(subscription.showed_up_at)
        self.assertFalse(subscription.showed_up)

    def test_inscricoes_sao_ordenadas_pela_data_de_inscricao(self):
        later = self.subscribe(event=self.other_event)
        first = self.subscribe()
        Subscription.objects.filter(pk=later.pk).update(created_at=T0 + timedelta(minutes=1))
        self.assertEqual(list(Subscription.objects.filter(volunteer=self.clara.volunteer)), [first, later])

    def test_voluntario_com_inscricao_nao_pode_ser_excluido(self):
        subscription = self.subscribe()
        with self.assertRaises(ProtectedError), transaction.atomic():
            self.clara.volunteer.delete()
        self.assertTrue(Subscription.objects.filter(pk=subscription.pk).exists())

    def test_minhas_inscricoes_consulta_somente_o_voluntario_da_sessao(self):
        own = [self.subscribe(), self.subscribe(event=self.other_event)]
        self.subscribe(self.joao)
        request = RequestFactory().get("/volunteer/mySubscriptions", {"volunteer_id": self.joao.volunteer.pk})
        request.user = self.clara
        view = MySubscriptions()
        view.setup(request)
        self.assertCountEqual(view.get_queryset(), own)

    def test_minhas_inscricoes_exige_perfil_de_voluntario(self):
        view = MySubscriptions()
        view.setup(RequestFactory().get("/"))
        view.request.user = self.casa
        self.assertFalse(view.test_func())
        view.request.user = AnonymousUser()
        self.assertFalse(view.test_func())
