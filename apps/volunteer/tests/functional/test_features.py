"""Um teste funcional por feature de inscrição do voluntário.

Cada método segue os passos do usuário pelas páginas e confere o que ele vê e o
que ficou gravado, conforme os CAs da feature no OpenProject. As regras isoladas
de modelos, formulários e views ficam nos testes unitários do app.
"""
from django.test import TestCase, tag
from django.urls import reverse

from apps.core.tests import ScenarioMixin
from apps.organization.models import Event
from apps.volunteer.models import Subscription


@tag("functional")
class FeatureInscricoesTests(ScenarioMixin, TestCase):
    def test_feature_30541_inscricao_em_um_evento(self):
        """Feature #30541 — Inscrição em um evento a partir da listagem e dos detalhes."""
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(reverse("event:list_events")), self.event.get_absolute_url())
        subscribe_url = reverse("volunteer:subscribe", args=[self.event.slug])
        self.assertContains(self.client.get(self.event.get_absolute_url()), f'action="{subscribe_url}"')

        response = self.client.post(subscribe_url, follow=True)

        self.assertEqual(response.request["PATH_INFO"], self.event.get_absolute_url())
        self.assertContains(response, "Inscrição realizada!")
        self.assertContains(response, "9 de 10 disponíveis")
        self.assertContains(response, f'action="{reverse("volunteer:unsubscribe", args=[self.event.slug])}"')
        self.assertTrue(Subscription.objects.filter(event=self.event, volunteer=self.clara.volunteer).exists())

    def test_feature_30542_cancelamento_de_inscricao(self):
        """Feature #30542 — Cancelamento de inscrição pela listagem (CAs #31570, #31571 e #31575)."""
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        self.client.force_login(self.clara)
        unsubscribe_url = reverse("volunteer:unsubscribe", args=[self.event.slug])
        listing = self.client.get(reverse("volunteer:mySubscriptions")).content.decode()
        self.assertIn(f'action="{unsubscribe_url}"', listing)
        self.assertIn("return confirm(", listing)

        response = self.client.post(unsubscribe_url, follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("volunteer:mySubscriptions"))
        self.assertContains(response, "Desinscrição realizada com sucesso!")
        self.assertNotContains(response, unsubscribe_url)
        self.assertFalse(Subscription.objects.filter(event=self.event, volunteer=self.clara.volunteer).exists())
        self.assertEqual(self.event.remaining_spots, 10)

    def test_feature_30998_listagem_de_inscricoes(self):
        """Feature #30998 — Listagem de inscrições do voluntário (CAs #31554–#31560)."""
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.other_event)
        self.client.force_login(self.joao)
        self.assertContains(self.client.get(reverse("volunteer:mySubscriptions")), "Nenhuma inscrição ainda")
        visita = Event.objects.create(
            title="Visita ao abrigo", description="Apoio", local="Abrigo", event_date=self.event.event_date, spots=5, duration=2,
        )
        Subscription.objects.create(volunteer=self.joao.volunteer, event=visita)
        self.client.force_login(self.clara)

        response = self.client.get(reverse("volunteer:mySubscriptions"))

        self.assertCountEqual([s.event_id for s in response.context["MySubscriptions"]], [self.event.pk, self.other_event.pk])
        self.assertNotContains(response, visita.title)
        for event, date in ((self.event, "21/05/2030"), (self.other_event, "22/05/2030")):
            self.assertContains(response, event.title)
            self.assertContains(response, event.local)
            self.assertContains(response, date)
            self.assertContains(response, f'href="{event.get_absolute_url()}"')
        self.assertContains(self.client.get(self.event.get_absolute_url()), self.event.description)
