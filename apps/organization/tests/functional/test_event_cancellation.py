"""Disponibilidade centralizada no modelo e cancelamento sem apagar o histórico."""

import csv
from datetime import timedelta
from io import BytesIO, StringIO
from unittest.mock import PropertyMock, patch

from django.test import Client, TestCase, tag
from django.urls import reverse
from openpyxl import load_workbook

from apps.core.tests import ScenarioMixin, T0
from apps.organization.models import Event
from apps.volunteer.models import EventInterest, Subscription


@tag("functional")
class EventCancellationTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.url = reverse("event:cancel_event", args=[self.event.slug])
        self.event.check_in_activated = True
        self.event.save()
        self.checked = Subscription.objects.create(
            event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0
        )
        self.pending = Subscription.objects.create(event=self.event, volunteer=self.joao.volunteer)
        EventInterest.objects.create(event=self.event, volunteer=self.joao.volunteer)
        self.client.force_login(self.casa)

    def test_responsavel_confirma_cancelamento_sem_apagar_evento_ou_historico(self):
        self.assertContains(self.client.get(self.event.get_absolute_url()), f'href="{self.url}"')
        self.assertContains(self.client.get(reverse("event:list_my_events")), f'href="{self.url}"')
        before_subscriptions = list(Subscription.objects.order_by("pk").values())
        before_interests = list(EventInterest.objects.order_by("pk").values())
        organizers = list(self.event.organizers.values_list("pk", flat=True))
        confirmation = self.client.get(self.url)
        self.assertContains(confirmation, f'Cancelar "{self.event.title}"?')
        self.assertContains(confirmation, "Confirmar cancelamento")
        self.event.refresh_from_db()
        self.assertFalse(self.event.canceled)
        response = self.client.post(self.url, follow=True)
        self.assertEqual(response.request["PATH_INFO"], self.event.get_absolute_url())
        self.assertContains(response, "Evento cancelado com sucesso.")
        self.assertContains(response, "Cancelado")
        self.assertNotContains(response, f'href="{self.url}"')
        self.event.refresh_from_db()
        self.assertTrue(self.event.canceled)
        self.assertFalse(self.event.is_active)
        self.assertEqual(list(Subscription.objects.order_by("pk").values()), before_subscriptions)
        self.assertEqual(list(EventInterest.objects.order_by("pk").values()), before_interests)
        self.assertEqual(list(self.event.organizers.values_list("pk", flat=True)), organizers)
        self.other_event.refresh_from_db()
        self.assertFalse(self.other_event.canceled)

    def test_cancelamento_e_idempotente_e_ignora_campos_forjados(self):
        self.assertRedirects(self.client.post(self.url), self.event.get_absolute_url())
        response = self.client.post(self.url, {
            "canceled": False, "title": "Alterado", "event": self.other_event.pk,
        }, follow=True)
        self.assertContains(response, "Este evento já está cancelado.")
        self.event.refresh_from_db()
        self.assertTrue(self.event.canceled)
        self.assertEqual(self.event.title, "Mutirão")
        self.assertEqual(self.event.subscriptions.count(), 2)
        self.assertNotContains(self.client.get(self.url), "Confirmar cancelamento")

    def test_coorganizacao_tambem_pode_cancelar(self):
        self.event.organizers.add(self.other_org)
        self.client.force_login(self.vizinha)
        self.assertRedirects(self.client.post(self.url), self.event.get_absolute_url())
        self.event.refresh_from_db()
        self.assertTrue(self.event.canceled)

    def test_outra_organizacao_nao_cancela_por_url_direta_ou_troca_de_slug(self):
        self.client.force_login(self.vizinha)
        self.assertNotContains(self.client.get(self.event.get_absolute_url()), f'href="{self.url}"')
        for method in (self.client.get, self.client.post):
            self.assertEqual(method(self.url).status_code, 404)
        self.client.force_login(self.casa)
        other_url = reverse("event:cancel_event", args=[self.other_event.slug])
        self.assertEqual(self.client.post(other_url).status_code, 404)
        self.event.refresh_from_db()
        self.other_event.refresh_from_db()
        self.assertFalse(self.event.canceled)
        self.assertFalse(self.other_event.canceled)

    def test_anonimo_e_perfis_sem_organizacao_nao_acessam_cancelamento(self):
        self.client.logout()
        for method in (self.client.get, self.client.post):
            self.assertEqual(method(self.url).status_code, 302)
        for user in (self.clara, self.sem_perfil, self.admin):
            self.client.force_login(user)
            for method in (self.client.get, self.client.post):
                self.assertEqual(method(self.url).status_code, 403)
        self.event.refresh_from_db()
        self.assertFalse(self.event.canceled)

    def test_cancelamento_exige_post_e_csrf(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.casa)
        self.assertEqual(client.post(self.url).status_code, 403)
        for method in (self.client.put, self.client.patch, self.client.delete):
            self.assertEqual(method(self.url).status_code, 405)
        self.event.refresh_from_db()
        self.assertFalse(self.event.canceled)

    def test_cancelado_bloqueia_inscricao_qrcode_e_credenciamento_diretos(self):
        subscribe_url = reverse("volunteer:subscribe", args=[self.other_event.slug])
        self.other_event.canceled = True
        self.other_event.save()
        self.client.force_login(self.clara)
        response = self.client.post(subscribe_url, follow=True)
        self.assertContains(response, "Este evento está cancelado.")
        self.assertFalse(Subscription.objects.filter(event=self.other_event).exists())
        self.client.force_login(self.casa)
        self.client.post(self.url)
        self.client.force_login(self.clara)
        details = self.client.get(self.event.get_absolute_url())
        self.assertNotContains(details, f'action="{reverse("volunteer:subscribe", args=[self.event.slug])}"')
        self.assertNotContains(details, "Meu QR code")
        self.assertContains(self.client.get(reverse("volunteer:mySubscriptions")), "Evento cancelado")
        qr_url = reverse("volunteer:qrcode", args=[self.event.slug])
        self.assertEqual(self.client.get(qr_url).status_code, 404)
        self.client.force_login(self.casa)
        check_in_url = reverse("event:check_in", args=[self.event.slug, self.joao.volunteer.pk])
        self.assertEqual(self.client.get(check_in_url).status_code, 404)
        self.assertEqual(self.client.post(check_in_url).status_code, 404)
        self.pending.refresh_from_db()
        self.assertIsNone(self.pending.showed_up_at)

    def test_cancelado_mantem_acompanhamento_totais_e_exportacoes(self):
        self.client.post(self.url)
        response = self.client.get(reverse("event:event_attendance", args=[self.event.slug]))
        self.assertContains(response, "Evento cancelado")
        self.assertNotContains(response, 'id="open-checkin-scanner"')
        self.assertNotContains(response, "getUserMedia")
        self.assertEqual(response.context["totals"], {"registered": 2, "checked_in": 1, "not_checked_in": 1})
        expected = [["Nome", "Situação de credenciamento"], [self.clara.name, "Credenciado"], [self.joao.name, "Não credenciado"]]
        csv_response = self.client.get(reverse("event:export_participants", args=[self.event.slug]))
        rows = list(csv.reader(StringIO(csv_response.content.decode("utf-8-sig"), newline=""), delimiter=";"))
        self.assertEqual(rows, expected)
        excel_response = self.client.get(reverse("event:export_participants_excel", args=[self.event.slug]))
        workbook = load_workbook(BytesIO(excel_response.content), data_only=False)
        try:
            self.assertEqual([list(row) for row in workbook.active.values], expected)
        finally:
            workbook.close()

    def test_modelo_governa_as_acoes_de_inscricao_e_estado_da_tela(self):
        self.client.force_login(self.clara)
        with patch.object(Event, "is_active", new_callable=PropertyMock, return_value=False) as active:
            details = self.client.get(self.other_event.get_absolute_url())
            self.assertFalse(details.context["event_is_active"])
            self.assertNotContains(details, "Inscrever-se")
            self.client.post(reverse("volunteer:subscribe", args=[self.other_event.slug]))
            self.assertGreaterEqual(active.call_count, 2)
        self.assertFalse(Subscription.objects.filter(event=self.other_event).exists())

    def test_evento_iniciado_ou_sem_vagas_recusa_novas_inscricoes(self):
        self.client.force_login(self.clara)
        for event_date, spots in ((T0 - timedelta(seconds=1), 10), (T0, 10), (T0 + timedelta(days=1), 0)):
            with self.subTest(event_date=event_date, spots=spots):
                self.other_event.event_date = event_date
                self.other_event.spots = spots
                self.other_event.save()
                self.client.post(reverse("volunteer:subscribe", args=[self.other_event.slug]))
                self.assertFalse(Subscription.objects.filter(event=self.other_event).exists())

    def test_evento_lotado_ainda_permite_desistencia_e_credenciamento(self):
        self.event.spots = 2
        self.event.save()
        self.assertFalse(self.event.is_active)
        self.client.force_login(self.clara)
        details = self.client.get(self.event.get_absolute_url())
        self.assertContains(details, f'action="{reverse("volunteer:unsubscribe", args=[self.event.slug])}"')
        self.assertNotContains(details, "Inscrições abertas")
        self.event.event_date = T0
        self.event.save()
        self.assertEqual(self.client.get(reverse("volunteer:qrcode", args=[self.event.slug])).status_code, 200)
        self.client.force_login(self.casa)
        check_in_url = reverse("event:check_in", args=[self.event.slug, self.joao.volunteer.pk])
        self.assertEqual(self.client.post(check_in_url).status_code, 302)
        self.pending.refresh_from_db()
        self.assertEqual(self.pending.showed_up_at, T0)

    def test_evento_lotado_ou_iniciado_tambem_pode_ser_cancelado(self):
        for event_date in (T0, T0 + timedelta(days=1)):
            self.event.event_date = event_date
            self.event.spots = 2
            self.event.canceled = False
            self.event.save()
            self.assertFalse(self.event.is_active)
            self.client.post(self.url)
            self.event.refresh_from_db()
            self.assertTrue(self.event.canceled)

    def test_filtros_do_banco_correspondem_a_is_active_e_nao_duplicam_vagas(self):
        self.event.organizers.add(self.other_org)
        expired = Event.objects.create(title="Iniciado", local="Praça", description="Teste", event_date=T0, spots=10, duration=1)
        full = Event.objects.create(title="Lotado", local="Praça", description="Teste", event_date=T0 + timedelta(days=1), spots=0, duration=1)
        self.other_event.canceled = True
        self.other_event.save()
        self.assertEqual({e.pk for e in Event.objects.active()}, {self.event.pk})
        self.assertEqual({e.pk for e in Event.objects.active(False)}, {self.other_event.pk, expired.pk, full.pk})
        for event in Event.objects.with_participant_count():
            self.assertEqual(Event.objects.active().filter(pk=event.pk).exists(), event.is_active)
        response = self.client.get(reverse("event:list_events"), {"open": "true"})
        self.assertEqual(list(response.context["object_list"]), [self.event])
        self.assertEqual(response.context["object_list"][0].remaining_spots, 8)
        self.client.post(self.url)
        listing = self.client.get(reverse("event:list_my_events"))
        self.assertContains(listing, "Cancelado")
        self.assertNotContains(listing, f'href="{self.url}"')

    def test_estado_da_lista_nao_consulta_banco_por_evento(self):
        with self.assertNumQueries(1):
            events = list(Event.objects.with_participant_count())
            values = [(event.is_active, event.remaining_spots) for event in events]
        self.assertCountEqual(values, [(True, 10), (True, 8)])
