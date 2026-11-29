"""Regras dos modelos de organização, evento e Pix."""

from datetime import timedelta

from django.db import transaction
from django.db.models.deletion import ProtectedError
from django.test import SimpleTestCase, TestCase, tag
from django.urls import reverse

from apps.core.tests import T0, ScenarioMixin, WithoutExampleDataMixin, case
from apps.organization.models import Event, Organization, OrganizationPix
from apps.user.models import User
from apps.volunteer.models import Subscription


@tag("unit")
class EventModelTests(SimpleTestCase):
    def test_texto_do_evento_e_o_titulo(self):
        self.assertEqual(str(Event(title="Mutirão")), "Mutirão")

    def test_url_absoluta_aponta_para_os_detalhes(self):
        self.assertEqual(Event(slug="mutirao").get_absolute_url(), reverse("event:event_details", args=["mutirao"]))

    def test_texto_da_organizacao_e_o_nome_da_conta(self):
        self.assertEqual(str(Organization(user=User(name="Casa Amiga"))), "Casa Amiga")


@tag("unit")
class EventSlugTests(WithoutExampleDataMixin, TestCase):
    def make(self, title, **values):
        return Event.objects.create(
            title=title, description="Limpeza", local="Praça", event_date=T0, spots=10, duration=2, **values,
        )

    def test_slug_e_gerado_a_partir_do_titulo(self):
        self.assertEqual(self.make("Mutirão da Praça").slug, "mutirao-da-praca")

    def test_slug_acompanha_a_alteracao_do_titulo(self):
        event = self.make("Mutirão")
        event.title = "Campanha de Inverno"
        event.save()
        event.refresh_from_db()
        self.assertEqual(event.slug, "campanha-de-inverno")

    def test_slug_informado_e_substituido_pelo_do_titulo(self):
        self.assertEqual(self.make("Feira", slug="outro-slug").slug, "feira")

    def test_eventos_sao_ordenados_pelo_titulo(self):
        self.make("Bravo")
        self.make("Alfa")
        self.assertEqual(list(Event.objects.values_list("title", flat=True)), ["Alfa", "Bravo"])

    def test_credenciamento_vem_desativado(self):
        self.assertFalse(self.make("Mutirão").check_in_activated)


@tag("unit")
class EventPersistenciaTests(ScenarioMixin, TestCase):
    """Relações persistidas no banco de testes."""

    @case("TC-S1-US31241-bloqueio-inscritos")
    def test_protecao_evento_inscrito(self):
        subscription = Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        with self.assertRaises(ProtectedError), transaction.atomic():
            self.event.delete()
        self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())
        self.assertTrue(Subscription.objects.filter(pk=subscription.pk).exists())

    def test_evento_sem_inscricoes_pode_ser_excluido(self):
        self.event.delete()
        self.assertFalse(Event.objects.filter(title="Mutirão").exists())

    def test_organizacao_acessa_os_proprios_eventos(self):
        self.assertEqual(list(self.org.events.all()), [self.event])
        self.assertEqual(list(self.other_org.events.all()), [self.other_event])

    def test_vagas_restantes_nao_ficam_negativas_por_inscricao_de_outro_evento(self):
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.other_event)
        self.assertEqual(self.event.remaining_spots, 10)
        self.assertEqual(self.other_event.remaining_spots, 9)


def availability_test(variation, spots, expected):
    @case("SPEC-S1-US31124-CA31606", variation)
    def check(self):
        self.event.spots = spots
        self.event.save()
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.event)
        self.assertEqual(self.event.remaining_spots, expected)
        self.assertEqual(self.other_event.remaining_spots, 10)
    return check


for variation, spots, expected in [("V01", 10, 8), ("V02", 2, 0)]:
    setattr(EventPersistenciaTests, f"test_disponibilidade_{variation}", availability_test(variation, spots, expected))


@tag("unit")
class OrganizationPixModelTests(SimpleTestCase):
    def test_dados_completos_exigem_chave_e_beneficiario(self):
        for key, beneficiary, expected in (
            ("contato@example.com", "Casa Amiga", True),
            ("", "Casa Amiga", False),
            ("contato@example.com", "", False),
            (" \t ", "Casa Amiga", False),
            ("contato@example.com", " \t ", False),
        ):
            with self.subTest(key=key, beneficiary=beneficiary):
                donation = OrganizationPix(key=key, beneficiary=beneficiary)

                self.assertIs(donation.has_complete_data, expected)
