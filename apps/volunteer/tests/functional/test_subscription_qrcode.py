from django.test import TestCase, tag
from django.urls import reverse
from django.utils.html import json_script

from apps.core.tests import ScenarioMixin
from apps.volunteer.models import Subscription


@tag("functional")
class SubscriptionQRCodeTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        for event in (self.event, self.other_event):
            event.check_in_activated = True
            event.save(update_fields=["check_in_activated"])
        self.subscription = Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer)
        self.list_url = reverse("volunteer:mySubscriptions")
        self.qr_url = reverse("volunteer:qrcode", args=[self.event.slug])

    def test_qr_code_corresponde_a_inscricao_selecionada_na_lista(self):
        Subscription.objects.create(event=self.other_event, volunteer=self.clara.volunteer)
        self.client.force_login(self.clara)
        listing = self.client.get(self.list_url)
        for event in (self.event, self.other_event):
            with self.subTest(event=event.title):
                qr_url = reverse("volunteer:qrcode", args=[event.slug])
                self.assertContains(listing, f'href="{qr_url}" aria-label="Meu QR code para {event.title}"')
                response = self.client.get(qr_url, HTTP_REFERER=f"http://testserver{self.list_url}")
                check_in_url = reverse("event:check_in", args=[event.slug, self.clara.volunteer.pk])
                self.assertContains(response, json_script(check_in_url, "volunteer-qrcode-link"))
                self.assertContains(response, event.title)

    def test_url_direta_recusa_quem_nao_tem_a_inscricao(self):
        self.client.force_login(self.joao)
        self.assertNotContains(self.client.get(self.list_url), self.qr_url)
        response = self.client.get(self.qr_url)
        self.assertNotContains(response, self.event.title, status_code=404)
        self.assertNotContains(response, "volunteer-qrcode-link", status_code=404)

        self.client.force_login(self.casa)
        self.assertEqual(self.client.get(self.qr_url).status_code, 403)
        self.client.logout()
        self.assertEqual(self.client.get(self.qr_url).status_code, 302)

    def test_evento_sem_check_in_ou_cancelado_oculta_botao_e_url_antiga_exibe_erro(self):
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(self.list_url), self.qr_url)
        for check_in_activated, canceled in ((False, False), (True, True)):
            with self.subTest(check_in_activated=check_in_activated, canceled=canceled):
                self.event.check_in_activated = check_in_activated
                self.event.canceled = canceled
                self.event.save(update_fields=["check_in_activated", "canceled"])

                self.assertNotContains(self.client.get(self.list_url), self.qr_url)
                response = self.client.get(self.qr_url)
                self.assertContains(response, "Não foi possível carregar o QR code desta inscrição.", status_code=404)
                self.assertNotContains(response, "volunteer-qrcode-link", status_code=404)

    def test_inscricao_removida_apos_abrir_a_lista_nao_exibe_qr_code_de_outro_evento(self):
        Subscription.objects.create(event=self.other_event, volunteer=self.clara.volunteer)
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(self.list_url), self.qr_url)
        self.subscription.delete()

        response = self.client.get(self.qr_url)
        self.assertContains(response, "Não foi possível carregar o QR code desta inscrição.", status_code=404)
        self.assertNotContains(response, "volunteer-qrcode-link", status_code=404)
        self.assertNotContains(response, self.other_event.title, status_code=404)
