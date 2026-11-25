"""Bug #33378 / tasks #34948, #34949 e #34952: credenciamento nos detalhes."""

from datetime import timedelta

from django.test import TestCase, tag
from django.urls import reverse
from django.utils import timezone

from apps.core.tests import ScenarioMixin, T0
from apps.volunteer.models import Subscription


@tag("functional")
class OwnEventCheckInTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.event.check_in_activated = True
        self.event.save()
        self.client.force_login(self.clara)
        self.url = self.event.get_absolute_url()

    def test_voluntario_inscrito_e_credenciado_ve_situacao_e_horario(self):
        subscription = Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0)
        response = self.client.get(self.url)
        self.assertEqual(response.context["volunteer_subscription"], subscription)
        self.assertTrue(response.context["is_subscribe"])
        self.assertContains(response, 'aria-label="Seu credenciamento"')
        self.assertContains(response, "Credenciado")
        self.assertContains(response, "Confirmado em 14/05/2030 09:00.")
        self.assertNotContains(response, "Você ainda não foi credenciado")

    def test_voluntario_inscrito_sem_credenciamento_ve_estado_pendente(self):
        subscription = Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer)
        response = self.client.get(self.url)
        self.assertEqual(response.context["volunteer_subscription"], subscription)
        self.assertFalse(response.context["volunteer_subscription"].showed_up)
        self.assertContains(response, "Não credenciado")
        self.assertContains(response, "Você ainda não foi credenciado")
        self.assertNotContains(response, "Confirmado em")

    def test_voluntario_sem_inscricao_nao_ve_situacao_de_credenciamento(self):
        Subscription.objects.create(event=self.event, volunteer=self.joao.volunteer, showed_up_at=T0)
        response = self.client.get(self.url)
        self.assertIsNone(response.context["volunteer_subscription"])
        self.assertFalse(response.context["is_subscribe"])
        self.assertNotContains(response, 'aria-label="Seu credenciamento"')
        self.assertNotContains(response, "Não credenciado")
        self.assertNotContains(response, "Confirmado em")

    def test_evento_sem_credenciamento_nao_exibe_pendencia_para_inscrito(self):
        Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer)
        self.event.check_in_activated = False
        self.event.save()
        response = self.client.get(self.url)
        self.assertTrue(response.context["is_subscribe"])
        self.assertContains(response, "Credenciamento não habilitado")
        self.assertNotContains(response, "Não credenciado")
        self.assertNotContains(response, "Você ainda não foi credenciado")
        self.assertNotContains(response, "Confirmado em")
        self.assertNotContains(response, "Meu QR code")

    def test_desabilitar_credenciamento_preserva_confirmacao_ja_registrada(self):
        Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0)
        self.event.check_in_activated = False
        self.event.save()
        response = self.client.get(self.url)
        self.assertContains(response, "Credenciado")
        self.assertContains(response, "Confirmado em 14/05/2030 09:00.")
        self.assertNotContains(response, "Credenciamento não habilitado")

    def test_isolamento_entre_usuarios_eventos_e_parametros_forjados(self):
        self.other_event.check_in_activated = True
        self.other_event.save()
        clara_first = Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0)
        joao_first = Subscription.objects.create(event=self.event, volunteer=self.joao.volunteer)
        clara_second = Subscription.objects.create(event=self.other_event, volunteer=self.clara.volunteer)
        joao_second = Subscription.objects.create(event=self.other_event, volunteer=self.joao.volunteer, showed_up_at=T0 + timedelta(hours=1))
        for user, event, expected, forged in (
            (self.clara, self.event, clara_first, joao_first),
            (self.joao, self.event, joao_first, clara_first),
            (self.clara, self.other_event, clara_second, joao_second),
            (self.joao, self.other_event, joao_second, clara_second),
        ):
            with self.subTest(user=user.username, event=event.title):
                self.client.force_login(user)
                response = self.client.get(event.get_absolute_url(), {
                    "volunteer": forged.volunteer_id, "subscription_id": forged.pk,
                })
                self.assertEqual(response.context["volunteer_subscription"], expected)
                if expected.showed_up:
                    moment = timezone.localtime(expected.showed_up_at).strftime("%d/%m/%Y %H:%M")
                    self.assertContains(response, f"Confirmado em {moment}.")
                    self.assertNotContains(response, "Não credenciado")
                else:
                    self.assertContains(response, "Não credenciado")
                    self.assertNotContains(response, "Confirmado em")

    def test_historico_fica_visivel_apos_inicio_ou_cancelamento_e_checkin_desabilitado(self):
        Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0)
        self.event.event_date = T0 - timedelta(days=1)
        self.event.check_in_activated = False
        self.event.canceled = True
        self.event.save()
        response = self.client.get(self.url)
        self.assertContains(response, "Confirmado em 14/05/2030 09:00.")
        self.assertContains(response, "Cancelado")

    def test_sem_perfil_voluntario_e_anonimo_nao_recebem_inscricao_alheia(self):
        Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0)
        for user in (self.casa, self.sem_perfil, self.admin):
            self.client.force_login(user)
            response = self.client.get(self.url)
            self.assertIsNone(response.context["volunteer_subscription"])
            self.assertNotContains(response, 'aria-label="Seu credenciamento"')
        self.client.logout()
        self.assertEqual(self.client.get(self.url).status_code, 302)

    def test_credenciamento_existente_passa_a_aparecer_ao_reabrir_detalhes(self):
        Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer)
        self.assertContains(self.client.get(self.url), "Não credenciado")
        self.event.check_in_activated = True
        self.event.save()
        self.client.force_login(self.casa)
        check_in = reverse("event:check_in", args=[self.event.slug, self.clara.volunteer.pk])
        self.assertEqual(self.client.post(check_in).status_code, 302)
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(self.url), "Confirmado em 14/05/2030 09:00.")
