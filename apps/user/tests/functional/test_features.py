"""Um teste funcional por feature de contas, sessão, perfil e seguimento.

Cada método segue os passos do usuário pelas páginas e confere o que ele vê e o
que ficou gravado. Negativos, limites e variações continuam em integration/test_contas.py.
"""
from django.contrib.auth import SESSION_KEY
from django.test import Client, TestCase, tag
from django.urls import reverse

from apps.core.tests import PASSWORD, ScenarioMixin
from apps.organization.models import Organization
from apps.social.models import Post
from apps.user.models import Follow, User
from apps.volunteer.models import Volunteer


@tag("functional")
class FeatureContasTests(ScenarioMixin, TestCase):
    def changelist_action(self, action, **extra):
        data = {"action": action, "_selected_action": [str(self.clara.pk)], "select_across": "0", **extra}
        return self.client.post(reverse("admin:user_user_changelist"), data, follow=True)

    def test_feature_30408_cadastro_basico_de_voluntario(self):
        """Feature #30408 — Cadastro básico de voluntário: preencher, criar a conta e entrar."""
        form = self.client.get(reverse("user:signup_volunteer"))
        for field in ("name", "email", "username", "cpf", "password1", "password2"):
            self.assertContains(form, f'name="{field}"')

        response = self.client.post(reverse("user:signup_volunteer"), self.signup_data(), follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("event:list_events"))
        account = User.objects.get(email="novo@example.com")
        self.assertTrue(Volunteer.objects.filter(user=account).exists())
        self.assertFalse(Organization.objects.filter(user=account).exists())
        self.assertTrue(account.check_password(PASSWORD))
        self.assertEqual(int(self.client.session[SESSION_KEY]), account.pk)

    def test_feature_30410_cadastro_basico_de_organizacao(self):
        """Feature #30410 — Cadastro básico de organização (CAs #32638–#32641)."""
        form = self.client.get(reverse("user:signup_organization"))
        for field in ("name", "email", "username", "cnpj", "password1", "password2"):
            self.assertContains(form, f'name="{field}"')

        invalid = self.client.post(reverse("user:signup_organization"), self.signup_data("organization", cnpj="11111111111111"))
        self.assertEqual(invalid.status_code, 200)
        self.assertContains(invalid, invalid.context["form"].errors["cnpj"][0])
        self.assertFalse(User.objects.filter(email="novo@example.com").exists())

        response = self.client.post(reverse("user:signup_organization"), self.signup_data("organization"), follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("event:list_events"))
        self.assertContains(response, "Organização cadastrada com sucesso!")
        account = User.objects.get(email="novo@example.com")
        self.assertEqual(Organization.objects.get(user=account).cnpj, "12.345.678/0001-95")
        self.assertEqual(int(self.client.session[SESSION_KEY]), account.pk)

    def test_feature_30665_acesso_ao_sistema_com_dados_pessoais_basicos(self):
        """Feature #30665 — Acesso ao sistema: senha errada é recusada, a correta abre a sessão."""
        page = self.client.get(reverse("user:login"))
        self.assertContains(page, 'name="username"')
        self.assertContains(page, 'name="password"')

        wrong = self.client.post(reverse("user:login"), {"username": self.clara.email, "password": "senha errada"})
        self.assertContains(wrong, wrong.context["form"].non_field_errors()[0])
        self.assertNotIn(SESSION_KEY, self.client.session)

        response = self.client.post(reverse("user:login"), {"username": self.clara.email, "password": PASSWORD}, follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("event:list_events"))
        self.assertContains(response, self.clara.name)
        self.assertEqual(int(self.client.session[SESSION_KEY]), self.clara.pk)

    def test_feature_30902_encerramento_de_sessao(self):
        """Feature #30902 — Encerramento de sessão: sair pelo menu e perder o acesso privado."""
        self.client.login(username=self.clara.email, password=PASSWORD)
        page = self.client.get(reverse("event:list_events"))
        self.assertContains(page, f'action="{reverse("user:logout")}"')

        response = self.client.post(reverse("user:logout"), follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("user:login"))
        self.assertNotIn(SESSION_KEY, self.client.session)
        private = reverse("volunteer:mySubscriptions")
        self.assertRedirects(self.client.get(private), f"{reverse('user:login')}?next={private}")

    def test_feature_30909_consulta_de_perfil_de_usuario(self):
        """Feature #30909 — Consulta de perfil: admin consulta a conta e o usuário vê o próprio perfil."""
        self.client.force_login(self.admin)
        listing = self.client.get(reverse("admin:user_user_changelist"), {"q": "Clara"})
        self.assertEqual([account.pk for account in listing.context["cl"].result_list], [self.clara.pk])
        for value in (self.clara.name, self.clara.email, "Voluntário"):
            self.assertContains(listing, value)
        details = self.client.get(reverse("admin:user_user_change", args=[self.clara.pk]))
        self.assertContains(details, self.clara.username)
        self.assertNotContains(details, PASSWORD)

        self.client.force_login(self.clara)
        profile = self.client.get(reverse("user:profile", args=[self.clara.pk]))

        for value in (self.clara.name, f"@{self.clara.username}", "Voluntário"):
            self.assertContains(profile, value)
        self.assertNotContains(profile, ">Seguir</button>")

    def test_feature_30420_alteracao_dos_dados_do_perfil(self):
        """Feature #30420 — Alteração dos dados do perfil pelo admin (CA #32188: confirmar a alteração)."""
        self.client.force_login(self.admin)
        url = reverse("admin:user_user_change", args=[self.clara.pk])
        self.assertContains(self.client.get(url), self.clara.name)

        response = self.client.post(url, {
            "username": self.clara.username, "name": "Clara Atualizada", "email": self.clara.email, "_save": "Salvar",
        }, follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("admin:user_user_changelist"))
        self.assertContains(response, "foi alterado com sucesso")
        self.assertContains(response, "Clara Atualizada")
        self.clara.refresh_from_db()
        self.assertEqual(self.clara.name, "Clara Atualizada")

    def test_feature_30421_exclusao_do_perfil(self):
        """Feature #30421 — Exclusão do perfil: desativar com confirmação, bloquear acesso e reativar."""
        self.client.force_login(self.admin)
        listing = self.client.get(reverse("admin:user_user_changelist"))
        self.assertContains(listing, 'value="deactivate_users"')
        self.assertNotContains(listing, 'value="delete_selected"')

        confirmation = self.changelist_action("deactivate_users")
        self.assertContains(confirmation, "Confirmar desativação")
        self.clara.refresh_from_db()
        self.assertTrue(self.clara.is_active)

        done = self.changelist_action("deactivate_users", confirm="yes")
        self.assertContains(done, "1 usuário(s) desativado(s).")
        self.clara.refresh_from_db()
        self.assertFalse(self.clara.is_active)
        self.assertTrue(Volunteer.objects.filter(user=self.clara).exists())
        self.assertFalse(Client().login(username=self.clara.email, password=PASSWORD))

        self.changelist_action("reactivate_users")
        self.assertTrue(Client().login(username=self.clara.email, password=PASSWORD))

    def test_feature_30982_inclusao_de_conta_seguida(self):
        """Feature #30982 — Inclusão de conta seguida: seguir pelo perfil do autor no feed."""
        Post.objects.create(author=self.casa, title="Mutirão no sábado", content="Venha ajudar")
        self.client.force_login(self.clara)
        profile = reverse("user:profile", args=[self.casa.pk])
        self.assertContains(self.client.get(reverse("social:feed")), f'href="{profile}"')
        self.assertContains(self.client.get(profile), ">Seguir</button>")

        response = self.client.post(reverse("user:follow", args=[self.casa.pk]), follow=True)

        self.assertEqual(response.request["PATH_INFO"], profile)
        self.assertContains(response, "Seguindo")
        self.assertNotContains(response, ">Seguir</button>")
        self.assertEqual(list(Follow.objects.values_list("follower", "followed")), [(self.clara.pk, self.casa.pk)])
