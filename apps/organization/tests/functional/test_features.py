"""Um teste funcional por feature de eventos, organizadoras e credenciamento.

Cada método segue os passos do usuário pelas páginas e confere o que ele vê e o
que ficou gravado, conforme os CAs da feature no OpenProject. As regras isoladas
de modelos, formulários e views ficam nos testes unitários do app.
"""
import re
from datetime import timedelta

from django.test import TestCase, tag
from django.urls import reverse
from django.utils import timezone

from apps.core.tests import ScenarioMixin
from apps.organization.models import Event
from apps.volunteer.models import Subscription


@tag("functional")
class FeatureEventosTests(ScenarioMixin, TestCase):
    def create_event(self, title, days=7, organizer=None, **values):
        event = Event.objects.create(
            title=title, description="Apoio comunitário", local="Praça Central",
            event_date=self.clock.return_value + timedelta(days=days), spots=10, duration=2, **values,
        )
        event.organizers.add(organizer or self.org)
        return event

    def card(self, response, title):
        cards = re.findall(r"<article\b.*?</article>", response.content.decode(), re.S)
        return next((card for card in cards if title in card), "")

    def test_feature_30538_listagem_dos_eventos(self):
        """Feature #30538 — Listagem dos eventos (CAs #31563–#31565)."""
        self.create_event("Feira encerrada", days=-2)
        self.client.force_login(self.clara)

        response = self.client.get(reverse("event:list_events"))

        self.assertContains(response, self.event.title)
        self.assertContains(response, self.other_event.title)
        self.assertNotContains(response, "Feira encerrada")
        card = self.card(response, self.event.title)
        for value in (self.event.local, timezone.localtime(self.event.event_date).strftime("%d/%m/%Y"), self.casa.name):
            self.assertIn(value, card)
        self.assertIn(self.event.get_absolute_url(), card)
        self.assertContains(self.client.get(self.event.get_absolute_url()), self.event.description)

    def test_feature_30540_consulta_dos_dados_de_um_evento_especifico(self):
        """Feature #30540 — Consulta dos dados de um evento específico (CAs #31604–#31608)."""
        self.client.force_login(self.clara)

        response = self.client.get(self.event.get_absolute_url())

        for value in (self.event.title, self.event.description, self.event.local, "21/05/2030", "09:00",
                      "2 horas", "10 de 10 disponíveis", "Inscrições abertas"):
            self.assertContains(response, value)
        self.assertContains(response, f'href="{reverse("core:home")}"')
        self.assertEqual(self.client.get(reverse("core:home"), follow=True).request["PATH_INFO"], reverse("event:list_events"))
        self.assertEqual(self.client.get(reverse("event:event_details", args=["inexistente"])).status_code, 404)

    def test_feature_30577_cadastro_de_evento(self):
        """Feature #30577 — Cadastro de evento: criar, salvar e sair para Meus eventos (CAs #32130/#32211)."""
        self.client.force_login(self.casa)
        meus_eventos = self.client.get(reverse("event:list_my_events"))
        self.assertContains(meus_eventos, f'href="{reverse("event:create_event")}"')
        form = self.client.get(reverse("event:create_event"))
        self.assertContains(form, 'type="datetime-local"')

        response = self.client.post(reverse("event:create_event"), self.event_data(title="Plantio de mudas"), follow=True)

        event = Event.objects.get(title="Plantio de mudas")
        self.assertEqual(list(event.organizers.all()), [self.org])
        self.assertEqual(response.request["PATH_INFO"], reverse("event:list_my_events"))
        self.assertContains(response, "Plantio de mudas")

    def test_feature_30579_consulta_dos_meus_eventos(self):
        """Feature #30579 — Consulta dos meus eventos (CAs #32216–#32218)."""
        self.client.force_login(self.casa)

        response = self.client.get(reverse("event:list_my_events"))

        self.assertEqual([event.pk for event in response.context["object_list"]], [self.event.pk])
        self.assertNotContains(response, self.other_event.title)
        card = self.card(response, self.event.title)
        for value in (self.event.local, timezone.localtime(self.event.event_date).strftime("%d/%m/%Y"), self.casa.name):
            self.assertIn(value, card)
        self.assertIn(self.event.get_absolute_url(), card)

    def test_feature_30581_exclusao_de_evento(self):
        """Feature #30581 — Exclusão de evento a partir de Meus eventos, com confirmação (CAs #31199/#31239)."""
        self.client.force_login(self.casa)
        delete_url = reverse("event:delete_event", args=[self.event.slug])
        self.assertIn(delete_url, self.card(self.client.get(reverse("event:list_my_events")), self.event.title))

        confirmation = self.client.get(delete_url)
        self.assertContains(confirmation, f'Excluir "{self.event.title}"?')
        self.assertEqual(confirmation.context["participants_count"], 0)
        self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())

        response = self.client.post(delete_url, {"_method": "DELETE"}, follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("event:list_events"))
        self.assertFalse(Event.objects.filter(pk=self.event.pk).exists())
        self.assertNotContains(response, self.event.title)

    def test_feature_30582_alteracao_de_evento(self):
        """Feature #30582 — Alteração de evento a partir dos detalhes, salvando e saindo (CAs #31204/#31245)."""
        self.client.force_login(self.casa)
        edit_url = reverse("event:edit_event", args=[self.event.slug])
        self.assertContains(self.client.get(self.event.get_absolute_url()), f'href="{edit_url}"')
        form = self.client.get(edit_url).context["form"]
        self.assertEqual(form["title"].value(), self.event.title)

        data = self.event_data(title=self.event.title, description="Limpeza e pintura da praça", spots=15,
                               organizers=form["organizers"].value())
        response = self.client.post(edit_url, data, follow=True)

        self.assertEqual(response.request["PATH_INFO"], self.event.get_absolute_url())
        self.assertContains(response, "Limpeza e pintura da praça")
        self.assertContains(response, "15 de 15 disponíveis")
        self.event.refresh_from_db()
        self.assertEqual(list(self.event.organizers.all()), [self.org])

    def test_feature_32224_busca_de_evento(self):
        """Feature #32224 — Busca de evento por título ou descrição (CAs #32672/#32673)."""
        self.client.force_login(self.clara)
        page = self.client.get(reverse("event:list_events"))
        self.assertContains(page, 'name="q"')

        by_title = self.client.get(reverse("event:list_events"), {"q": "Campanha"})
        by_description = self.client.get(reverse("event:list_events"), {"q": "limpeza"})

        self.assertEqual([event.pk for event in by_title.context["object_list"]], [self.other_event.pk])
        self.assertEqual([event.pk for event in by_description.context["object_list"]], [self.event.pk])
        self.assertContains(by_description, 'value="limpeza"')

    def test_feature_30938_listagem_de_voluntarios_por_evento(self):
        """Feature #30938 — Listagem de voluntários por evento (CAs #32486–#32489)."""
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.other_event)
        vazio = self.create_event("Sem inscritos")
        self.client.force_login(self.casa)
        volunteers_url = reverse("event:event_volunteers", args=[self.event.slug])
        self.assertContains(self.client.get(self.event.get_absolute_url()), f'href="{volunteers_url}"')

        response = self.client.get(volunteers_url)

        self.assertContains(response, self.clara.name)
        self.assertNotContains(response, self.joao.name)
        self.assertContains(
            self.client.get(reverse("event:event_volunteers", args=[vazio.slug])),
            "Não existem voluntários vinculados a este evento.",
        )

    def test_feature_30939_listagem_de_organizacoes_por_evento(self):
        """Feature #30939 — Listagem de organizações por evento (CAs #32493–#32496)."""
        sem_organizacao = self.create_event("Ação avulsa")
        sem_organizacao.organizers.clear()
        self.client.force_login(self.clara)

        response = self.client.get(self.event.get_absolute_url())

        section = re.search(r">Organizadores</h3>.*?</ul>", response.content.decode(), re.S).group()
        self.assertIn(self.casa.name, section)
        self.assertIn(reverse("user:profile", args=[self.casa.pk]), section)
        self.assertNotContains(response, self.vizinha.name)
        self.assertContains(
            self.client.get(sem_organizacao.get_absolute_url()), "Nenhuma organização vinculada a este evento.",
        )

    def test_feature_32616_credenciamento_do_evento(self):
        """Feature #32616 — Credenciamento: evento com check-in, QRCode do voluntário e confirmação (CAs #32618–#32621)."""
        self.client.force_login(self.casa)
        start = self.clock.return_value + timedelta(hours=1)
        self.client.post(reverse("event:create_event"), self.event_data(
            title="Vacinação", event_date=timezone.localtime(start).strftime("%Y-%m-%dT%H:%M"), check_in_activated=True,
        ))
        event = Event.objects.get(title="Vacinação")
        self.assertTrue(event.check_in_activated)

        self.client.force_login(self.clara)
        self.client.post(reverse("volunteer:subscribe", args=[event.slug]))
        qrcode_url = reverse("volunteer:qrcode", args=[event.slug])
        self.assertContains(self.client.get(event.get_absolute_url()), f'href="{qrcode_url}"')
        check_in_url = reverse("event:check_in", args=[event.slug, self.clara.volunteer.pk])
        self.assertContains(self.client.get(qrcode_url), check_in_url)

        self.clock.return_value = start
        self.client.force_login(self.casa)
        confirmation = self.client.get(check_in_url)
        self.assertContains(confirmation, self.clara.name)
        self.assertContains(confirmation, event.title)
        response = self.client.post(check_in_url, follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("event:event_attendance", args=[event.slug]))
        self.assertContains(response, "Usuário credenciado!")
        self.assertContains(response, "Credenciado")
        subscription = Subscription.objects.get(event=event, volunteer=self.clara.volunteer)
        self.assertEqual(subscription.showed_up_at, start)
        self.assertTrue(subscription.showed_up)
