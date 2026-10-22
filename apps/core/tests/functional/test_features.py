"""Um teste funcional por feature do OpenProject, percorrendo o fluxo principal.

Cada método segue os passos do usuário pelas páginas e confere o que ele vê e o
que ficou gravado. Negativos, limites e variações continuam em integration/test_geral.py.
"""
from django.contrib.auth import SESSION_KEY
from django.core.management import call_command
from django.test import TestCase, tag
from django.urls import reverse

from apps.core.tests import PASSWORD, ScenarioMixin


@tag("functional")
class FeatureGeralTests(ScenarioMixin, TestCase):
    def test_feature_31144_criacao_de_projeto_django(self):
        """Feature #31144 — Criação de projeto Django (CA #31212: o projeto deve rodar)."""
        call_command("check", verbosity=0)
        call_command("makemigrations", check=True, dry_run=True, verbosity=0)

        response = self.client.get(reverse("user:login"))

        self.assertContains(response, "Fazer login")

    def test_feature_32199_protecao_de_rotas_privadas(self):
        """Feature #32199 — Proteção de rotas privadas: anônimo passa pelo login e volta ao destino."""
        destino = reverse("event:list_events")
        login = f"{reverse('user:login')}?next={destino}"

        self.assertRedirects(self.client.get(destino), login)
        self.assertContains(self.client.get(login), f'value="{destino}"')
        response = self.client.post(
            login, {"username": self.clara.email, "password": PASSWORD, "next": destino}, follow=True,
        )

        self.assertEqual(response.request["PATH_INFO"], destino)
        self.assertContains(response, self.event.title)
        self.assertEqual(int(self.client.session[SESSION_KEY]), self.clara.pk)

    def test_feature_32200_protecao_de_rotas_especificas_org_e_vol(self):
        """Feature #32200 — Proteção de rotas específicas: cada perfil acessa só as próprias áreas."""
        criar_evento = reverse("event:create_event")
        inscricoes = reverse("volunteer:mySubscriptions")

        self.client.force_login(self.clara)
        menu = self.client.get(reverse("event:list_events"))
        self.assertContains(menu, f'href="{inscricoes}"')
        self.assertNotContains(menu, f'href="{criar_evento}"')
        self.assertEqual(self.client.get(inscricoes).status_code, 200)
        self.assertEqual(self.client.get(criar_evento).status_code, 403)

        self.client.force_login(self.casa)
        menu = self.client.get(reverse("event:list_events"))
        self.assertContains(menu, f'href="{criar_evento}"')
        self.assertNotContains(menu, f'href="{inscricoes}"')
        self.assertEqual(self.client.get(criar_evento).status_code, 200)
        self.assertEqual(self.client.get(inscricoes).status_code, 403)

        self.client.force_login(self.vizinha)
        self.assertEqual(self.client.get(reverse("event:edit_event", args=[self.event.slug])).status_code, 404)
