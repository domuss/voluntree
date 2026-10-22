"""Testes funcionais de cadastro, sessão, perfis, seguimento e administração.

Cenários das Sprints 1 e 2 identificados pelo ID da especificação e variação.
Cada método criado por uma matriz é executado de maneira independente.
"""
import re

from django.contrib.auth import SESSION_KEY, authenticate
from django.contrib.auth.models import Permission
from django.contrib.messages import get_messages
from django.test import Client, TestCase, tag
from django.urls import reverse

from apps.core.tests import PASSWORD, ScenarioMixin, case
from apps.organization.models import Organization
from apps.user.models import Follow, User
from apps.volunteer.models import Volunteer


@tag("functional")
class AccountsHTTPTests(ScenarioMixin, TestCase):
    def admin_login(self):
        self.client.force_login(self.admin)

    def action(self, name, confirm=False):
        data = {"action": name, "_selected_action": [str(self.clara.pk)], "select_across": "0"}
        if confirm:
            data["confirm"] = "yes"
        return self.client.post(reverse("admin:user_user_changelist"), data, follow=True)

    def assert_private(self, response, admin=False):
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse("admin:login" if admin else "user:login")), response.url)

    @case("TC-S1-US31140-cadastro")
    def test_volunteer_signup(self):
        self.assertContains(self.client.get(reverse("user:signup_volunteer")), 'name="cpf"')
        data = self.signup_data()
        response = self.client.post(reverse("user:signup_volunteer"), data, follow=True)
        self.assertEqual(response.status_code, 200)
        account = User.objects.get(email=data["email"])
        self.assertEqual(account.name, data["name"])
        self.assertEqual(account.username, data["username"])
        self.assertTrue(account.check_password(data["password1"]))
        self.assertEqual(Volunteer.objects.filter(user=account).count(), 1)
        self.assertFalse(Organization.objects.filter(user=account).exists())
        self.assertEqual(int(self.client.session[SESSION_KEY]), account.pk)

    @case("TC-S2-US31141-cadastro")
    def test_organization_signup(self):
        self.assertContains(self.client.get(reverse("user:signup_organization")), 'name="cnpj"')
        data = self.signup_data(kind="organization")
        response = self.client.post(reverse("user:signup_organization"), data, follow=True)
        self.assertEqual(response.status_code, 200)
        account = User.objects.get(email=data["email"])
        self.assertEqual(account.name, data["name"])
        self.assertTrue(account.check_password(data["password1"]))
        self.assertEqual(Organization.objects.filter(user=account).count(), 1)
        self.assertFalse(Volunteer.objects.filter(user=account).exists())
        self.assertEqual(int(self.client.session[SESSION_KEY]), account.pk)

    def invalid_signup(self, kind, changes, field, stored_cnpj=None):
        if stored_cnpj:
            self.org.cnpj = stored_cnpj
            self.org.save(update_fields=["cnpj"])
        data = self.signup_data(kind=kind, **changes)
        before = (User.objects.count(), Volunteer.objects.count(), Organization.objects.count())
        response = self.client.post(reverse("user:signup_" + kind), data)
        self.assertEqual(response.status_code, 200)
        self.assertIn(field, response.context["form"].errors)
        self.assertContains(response, str(response.context["form"].errors[field][0]))
        self.assertEqual((User.objects.count(), Volunteer.objects.count(), Organization.objects.count()), before)
        self.assertNotIn(SESSION_KEY, self.client.session)

    @case("TC-S1-US31137-login")
    def test_login(self):
        page = self.client.get(reverse("user:login"))
        self.assertContains(page, 'name="username"')
        self.assertContains(page, 'name="password"')
        response = self.client.post(reverse("user:login"), {"username": self.clara.email, "password": PASSWORD}, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(int(self.client.session[SESSION_KEY]), self.clara.pk)
        self.assertEqual(self.client.get(reverse("volunteer:mySubscriptions")).status_code, 200)

    @case("TC-S1-US31136-CA32111")
    def test_logout(self):
        self.client.force_login(self.clara)
        response = self.client.post(reverse("user:logout"))
        self.assertRedirects(response, reverse("user:login"))
        self.assertNotIn(SESSION_KEY, self.client.session)
        self.client.get(reverse("user:login"))
        self.assertNotIn(SESSION_KEY, self.client.session)

    @case("TC-S1-US31136-CA32112")
    def test_logout_private_access(self):
        self.client.force_login(self.clara)
        self.assertEqual(self.client.get(reverse("volunteer:mySubscriptions")).status_code, 200)
        self.client.post(reverse("user:logout"))
        self.assert_private(self.client.get(reverse("volunteer:mySubscriptions")))

    @case("TC-S1-US31100-CA32188")
    def test_admin_change_name(self):
        self.admin_login()
        response = self.client.post(reverse("admin:user_user_change", args=[self.clara.pk]), {
            "username": self.clara.username, "name": "Clara Atualizada", "email": self.clara.email,
            "_save": "Salvar"}, follow=True)
        self.assertEqual(response.status_code, 200)
        self.clara.refresh_from_db()
        self.assertEqual(self.clara.name, "Clara Atualizada")
        self.assertTrue(list(get_messages(response.wsgi_request)))
        self.assertContains(self.client.get(reverse("admin:user_user_change", args=[self.clara.pk])), "Clara Atualizada")

    @case("TC-S1-US31101-CA32192")
    def test_admin_deactivation_soft(self):
        self.admin_login()
        volunteer_pk = self.clara.volunteer.pk
        self.action("deactivate_users", confirm=True)
        self.clara.refresh_from_db()
        self.assertFalse(self.clara.is_active)
        self.assertTrue(Volunteer.objects.filter(pk=volunteer_pk, user=self.clara).exists())
        self.joao.refresh_from_db()
        self.assertTrue(self.joao.is_active)

    @case("TC-S1-US31101-CA32193")
    def test_admin_physical_delete_forbidden(self):
        self.admin_login()
        listing = self.client.get(reverse("admin:user_user_changelist"))
        self.assertNotContains(listing, 'value="delete_selected"')
        details = self.client.get(reverse("admin:user_user_change", args=[self.clara.pk]))
        self.assertNotContains(details, 'class="deletelink"')
        for method in ("get", "post"):
            response = getattr(self.client, method)(reverse("admin:user_user_delete", args=[self.clara.pk]))
            self.assertEqual(response.status_code, 403)
            self.assertTrue(User.objects.filter(pk=self.clara.pk).exists())
            self.assertTrue(Volunteer.objects.filter(user=self.clara).exists())

    @case("TC-S1-US31101-CA32194")
    def test_admin_deactivation_confirmation(self):
        self.admin_login()
        response = self.action("deactivate_users")
        self.assertContains(response, "Confirmar desativação")
        self.clara.refresh_from_db()
        self.assertTrue(self.clara.is_active)
        self.client.get(reverse("admin:user_user_changelist"))
        self.clara.refresh_from_db()
        self.assertTrue(self.clara.is_active)
        self.action("deactivate_users", confirm=True)
        self.clara.refresh_from_db()
        self.assertFalse(self.clara.is_active)

    @case("TC-S1-US31101-CA32195")
    def test_inactive_login_and_existing_session(self):
        old = Client()
        old.force_login(self.clara)
        self.admin_login()
        self.action("deactivate_users", confirm=True)
        fresh = Client()
        response = fresh.post(reverse("user:login"), {"username": self.clara.email, "password": PASSWORD})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertNotIn(SESSION_KEY, fresh.session)
        self.assert_private(old.get(reverse("volunteer:mySubscriptions")))

    @case("TC-S1-US31101-CA32196")
    def test_reactivate_restores_login(self):
        self.clara.is_active = False
        self.clara.save(update_fields=["is_active"])
        volunteer_pk = self.clara.volunteer.pk
        self.admin_login()
        self.action("reactivate_users")
        fresh = Client()
        response = fresh.post(reverse("user:login"), {"username": self.clara.email, "password": PASSWORD}, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(int(fresh.session[SESSION_KEY]), self.clara.pk)
        self.assertTrue(Volunteer.objects.filter(pk=volunteer_pk, user=self.clara).exists())

    @case("TC-S1-US31092-CA32179")
    def test_admin_consult_user(self):
        self.admin_login()
        listing = self.client.get(reverse("admin:user_user_changelist"))
        self.assertContains(listing, reverse("admin:user_user_change", args=[self.clara.pk]))
        page = self.client.get(reverse("admin:user_user_change", args=[self.clara.pk]))
        self.assertContains(page, self.clara.name)
        self.assertContains(page, self.clara.email)
        self.assertContains(page, self.clara.username)

    @case("TC-S1-US31092-CA32180")
    def test_admin_columns(self):
        self.admin_login()
        self.casa.is_active = False
        self.casa.save(update_fields=["is_active"])
        response = self.client.get(reverse("admin:user_user_changelist"))
        self.assertContains(response, 'column-name')
        self.assertContains(response, 'column-email')
        self.assertContains(response, 'column-profile_type')
        self.assertContains(response, 'column-is_active')
        self.assertContains(response, self.clara.name)
        self.assertContains(response, self.casa.email)
        self.assertContains(response, 'alt="True"')
        self.assertContains(response, 'alt="False"')

    @case("TC-S1-US31092-CA32182")
    def test_admin_password_not_visible(self):
        self.admin_login()
        self.assertNotContains(self.client.get(reverse("admin:user_user_changelist")), PASSWORD)
        self.assertNotContains(self.client.get(reverse("admin:user_user_change", args=[self.clara.pk])), PASSWORD)
        self.clara.refresh_from_db()
        self.assertNotEqual(self.clara.password, PASSWORD)

    @case("TC-S1-US31093-perfil-proprio")
    def test_own_profile(self):
        for actor, kind, document in ((self.clara, "Voluntário", self.clara.volunteer.cpf), (self.casa, "Organização", self.org.cnpj)):
            self.client.force_login(actor)
            response = self.client.get(reverse("user:profile", args=[actor.pk]))
            self.assertEqual(response.status_code, 200)
            section = re.search(r"<section\b.*?</section>", response.content.decode(), re.S).group()
            self.assertIn(actor.name, section)
            self.assertIn("@" + actor.username, section)
            self.assertIn(kind, section)
            for secret in (actor.email, document, PASSWORD):
                self.assertNotIn(secret, section)
            self.assertNotIn('>Seguir</button>', section)
            actor.name = ""
            actor.save(update_fields=["name"])
            response = self.client.get(reverse("user:profile", args=[actor.pk]))
            self.assertContains(response, actor.username)

    @case("TC-S2-US31116-CA32611")
    def test_follow(self):
        self.client.force_login(self.clara)
        response = self.client.post(reverse("user:follow", args=[self.casa.pk]), {"follower": self.joao.pk})
        self.assertRedirects(response, reverse("user:profile", args=[self.casa.pk]))
        self.assertEqual(Follow.objects.filter(follower=self.clara, followed=self.casa).count(), 1)
        self.assertFalse(Follow.objects.filter(follower=self.joao).exists())

    @case("TC-S2-US31116-CA32612")
    def test_follow_self_forbidden(self):
        self.client.force_login(self.clara)
        response = self.client.get(reverse("user:profile", args=[self.clara.pk]))
        self.assertNotContains(response, '>Seguir</button>')
        response = self.client.post(reverse("user:follow", args=[self.clara.pk]), follow=True)
        self.assertTrue(list(get_messages(response.wsgi_request)))
        self.assertFalse(Follow.objects.filter(follower=self.clara, followed=self.clara).exists())

    @case("TC-S2-US31116-CA32613")
    def test_follow_duplicate(self):
        self.client.force_login(self.clara)
        Follow.objects.create(follower=self.clara, followed=self.casa)
        self.client.post(reverse("user:follow", args=[self.casa.pk]))
        self.assertEqual(Follow.objects.filter(follower=self.clara, followed=self.casa).count(), 1)

    @case("TC-S2-US31116-CA32614")
    def test_follow_persistence(self):
        self.client.force_login(self.clara)
        self.client.post(reverse("user:follow", args=[self.casa.pk]))
        self.client.post(reverse("user:logout"))
        self.client.login(username=self.clara.email, password=PASSWORD)
        self.assertContains(self.client.get(reverse("user:profile", args=[self.casa.pk])), "Seguindo")
        self.assertTrue(Follow.objects.filter(follower=self.clara, followed=self.casa).exists())

    @case("TC-S2-US31116-CA32615")
    def test_follow_ui_indicator(self):
        self.client.force_login(self.clara)
        response = self.client.post(reverse("user:follow", args=[self.casa.pk]), follow=True)
        self.assertContains(response, "Seguindo")
        self.assertNotContains(response, '>Seguir</button>')
        self.assertContains(self.client.get(reverse("user:profile", args=[self.casa.pk])), "Seguindo")


# Validações de cadastro: uma requisição e um campo inválido por variação.
VOLUNTEER_INVALID = [
    ("V01", {"cpf": "11111111111"}, "cpf"),
    ("V02", {"cpf": "52998224725"}, "cpf"),
    ("V03", {"email": "CLARA@EXAMPLE.COM"}, "email"),
    ("V04", {"username": ""}, "username"),
    ("V05", {"password2": "SenhaDiferente!2030"}, "password2"),
    ("V06", {"password1": "123", "password2": "123"}, "password2"),
    ("V07", {"name": ""}, "name"),
    ("V08", {"email": "sem-arroba"}, "email"),
]
ORGANIZATION_INVALID = [
    ("V01", {"cnpj": "11111111111111"}, "cnpj", None),
    ("V02", {"cnpj": "11222333000181"}, "cnpj", None),
    ("V03", {"email": "ONG@EXAMPLE.COM"}, "email", None),
    ("V04", {"password2": "SenhaDiferente!2030"}, "password2", None),
    ("V05", {"username": ""}, "username", None),
    ("V06", {"password1": "123", "password2": "123"}, "password2", None),
    ("V07", {"cnpj": "11.222.333/0001-81"}, "cnpj", "11222333000181"),
    ("V08", {"cnpj": "11222333000181"}, "cnpj", "11.222.333/0001-81"),
]


def add_test(name, identifier, variation, body):
    body.__name__ = name
    setattr(AccountsHTTPTests, name, case(identifier, variation=variation)(body))


def invalid_factory(kind, changes, field, stored=None):
    def test(self):
        self.invalid_signup(kind, changes, field, stored)
    return test


for variation, changes, field in VOLUNTEER_INVALID:
    add_test("test_volunteer_invalid_" + variation.lower(), "SPEC-S1-US31140-validacoes-cadastro", variation,
             invalid_factory("volunteer", changes, field))
for variation, changes, field, stored in ORGANIZATION_INVALID:
    add_test("test_organization_invalid_" + variation.lower(), "SPEC-S2-US31141-validacoes-cadastro", variation,
             invalid_factory("organization", changes, field, stored))


def invalid_credentials_factory(email, password):
    def test(self):
        response = self.client.post(reverse("user:login"), {"username": email, "password": password})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].non_field_errors())
        self.assertContains(response, str(response.context["form"].non_field_errors()[0]))
        self.assertNotIn(SESSION_KEY, self.client.session)
        self.assert_private(self.client.get(reverse("volunteer:mySubscriptions")))
    return test


for variation, email, password in [("V01", "clara@example.com", "senha errada"), ("V02", "inexistente@example.com", PASSWORD)]:
    add_test("test_invalid_credentials_" + variation.lower(), "SPEC-S1-US31137-credenciais-invalidas", variation,
             invalid_credentials_factory(email, password))


def admin_filter_factory(params, expected_names):
    def test(self):
        # Massa exata exigida pela SPEC, sem perfis adicionais nos resultados.
        User.objects.exclude(pk__in=[self.admin.pk, self.clara.pk, self.casa.pk]).delete()
        self.casa.is_active = False
        self.casa.save(update_fields=["is_active"])
        self.client.force_login(self.admin)
        response = self.client.get(reverse("admin:user_user_changelist"), params)
        self.assertEqual(response.status_code, 200)
        expected = {getattr(self, name).pk for name in expected_names}
        self.assertEqual({account.pk for account in response.context["cl"].result_list}, expected)
    return test


for variation, params, expected in [
    ("V01", {"profile_type": "volunteer"}, ["clara"]),
    ("V02", {"profile_type": "organization"}, ["casa"]),
    ("V03", {"is_active__exact": "1"}, ["admin", "clara"]),
    ("V04", {"is_active__exact": "0"}, ["casa"]),
    ("V05", {"q": "Clara"}, ["clara"]),
    ("V06", {"q": "clara@example.com"}, ["clara"]),
    ("V07", {"profile_type": "organization", "is_active__exact": "0"}, ["casa"]),
]:
    add_test("test_admin_filter_" + variation.lower(), "SPEC-S1-US31092-CA32181", variation,
             admin_filter_factory(params, expected))


def profile_access_factory(variation):
    def test(self):
        if variation == "V01":
            self.assert_private(self.client.get(reverse("user:profile", args=[self.casa.pk])))
            self.client.force_login(self.clara)
            self.assertEqual(self.client.get(reverse("user:profile", args=[self.casa.pk])).status_code, 200)
        else:
            self.client.force_login(self.clara)
            self.assertEqual(self.client.get(reverse("user:profile", args=[self.casa.pk])).status_code, 200)
            target = max(User.objects.values_list("pk", flat=True)) + 100 if variation == "V02" else self.casa.pk
            if variation == "V03":
                self.casa.is_active = False
                self.casa.save(update_fields=["is_active"])
            self.assertEqual(self.client.get(reverse("user:profile", args=[target])).status_code, 404)
        self.assertEqual(User.objects.get(pk=self.clara.pk).email, self.clara.email)
    return test


for variation in ("V01", "V02", "V03"):
    add_test("test_profile_access_" + variation.lower(), "SPEC-S1-US31093-acesso", variation,
             profile_access_factory(variation))


def follow_access_factory(variation):
    def test(self):
        target = self.casa.pk
        if variation != "V01":
            self.client.force_login(self.clara)
        if variation == "V02":
            response = self.client.get(reverse("user:follow", args=[target]))
            self.assertEqual(response.status_code, 405)
        elif variation == "V03":
            response = self.client.post(reverse("user:follow", args=[max(User.objects.values_list("pk", flat=True)) + 100]))
            self.assertEqual(response.status_code, 404)
        elif variation == "V05":
            self.casa.is_active = False
            self.casa.save(update_fields=["is_active"])
            self.assertEqual(self.client.post(reverse("user:follow", args=[target])).status_code, 404)
        elif variation == "V04":
            client = Client(enforce_csrf_checks=True, raise_request_exception=False)
            client.force_login(self.clara)
            url = reverse("user:follow", args=[target])
            client.get(reverse("user:profile", args=[target]))
            self.assertEqual(client.post(url).status_code, 403)
            self.assertEqual(client.post(url, {"csrfmiddlewaretoken": "invalido"}).status_code, 403)
            self.assertFalse(Follow.objects.exists())
            self.assertEqual(client.post(url, {"csrfmiddlewaretoken": client.cookies["csrftoken"].value}).status_code, 302)
            self.assertTrue(Follow.objects.filter(follower=self.clara, followed=self.casa).exists())
            return
        else:
            self.assert_private(self.client.post(reverse("user:follow", args=[target])))
        self.assertFalse(Follow.objects.exists())
        # Controle positivo, após restaurar o alvo ativo e o ator autorizado.
        self.casa.is_active = True
        self.casa.save(update_fields=["is_active"])
        self.client.force_login(self.clara)
        self.assertEqual(self.client.post(reverse("user:follow", args=[target])).status_code, 302)
        self.assertEqual(Follow.objects.filter(follower=self.clara, followed=self.casa).count(), 1)
    return test


for variation in ("V01", "V02", "V03", "V04", "V05"):
    add_test("test_follow_access_" + variation.lower(), "SPEC-S2-US31116-acesso-seguimento", variation,
             follow_access_factory(variation))




# Testes administrativos existentes, preservados na organização por app.
@tag("functional")
class UserAdminTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = User.objects.create_superuser(
            username="admin", email="admin@example.com", name="Admin", password="Admin-test-739!"
        )
        cls.user = User.objects.create_user(
            username="clara", email="clara@example.com", name="Clara", password="User-test-739!"
        )
        Volunteer.objects.create(user=cls.user, cpf="52998224725")
        cls.organization = User.objects.create_user(
            username="ong", email="ong@example.com", name="Organização", is_active=False
        )
        Organization.objects.create(user=cls.organization, cnpj="11222333000181")

    def setUp(self):
        self.client.force_login(self.admin)
        self.url = reverse("admin:user_user_changelist")
        self.change_url = reverse("admin:user_user_change", args=[self.user.pk])

    def action(self, action, **extra):
        return self.client.post(self.url, {
            "action": action, "_selected_action": [self.user.pk], **extra,
        })

    def test_list_search_and_filters(self):
        response = self.client.get(self.url)
        self.assertContains(response, "Clara")
        self.assertContains(response, "clara@example.com")
        self.assertContains(response, "Voluntário")
        self.assertEqual(tuple(response.context["cl"].list_display[1:]),
                         ("name", "email", "profile_type", "is_active"))
        for query in ({"q": "Clara"}, {"q": "clara@example.com"},
                      {"profile_type": "volunteer"},
                      {"profile_type": "volunteer", "is_active__exact": "1"}):
            with self.subTest(query=query):
                response = self.client.get(self.url, query)
                self.assertEqual(list(response.context["cl"].result_list), [self.user])
        response = self.client.get(self.url, {"profile_type": "organization", "is_active__exact": "0"})
        self.assertEqual(list(response.context["cl"].result_list), [self.organization])
        response = self.client.get(self.url, {"profile_type": "none"})
        self.assertEqual(list(response.context["cl"].result_list), [self.admin])

    def test_password_is_not_exposed(self):
        response = self.client.get(self.change_url)
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "User-test-739!")
        self.assertNotContains(response, self.user.password)

    def test_edit_profile_and_ignore_type_and_status_tampering(self):
        response = self.client.post(self.change_url, {
            "username": "clara", "name": "Clara Atualizada", "email": "CLARA@example.com",
            "photo_url": "https://example.com/photo.png", "profile_type": "organization",
            "is_active": "", "_save": "Salvar",
        })
        self.assertEqual(response.status_code, 302)
        self.user.refresh_from_db()
        self.assertEqual(self.user.name, "Clara Atualizada")
        self.assertEqual(self.user.email, "clara@example.com")
        self.assertTrue(self.user.is_active)
        self.assertTrue(Volunteer.objects.filter(user=self.user).exists())
        self.assertFalse(Organization.objects.filter(user=self.user).exists())
        self.assertTrue(list(get_messages(response.wsgi_request)))

    def test_duplicate_email_rejected_on_edit(self):
        response = self.client.post(self.change_url, {
            "username": "clara", "name": "Clara", "email": "ONG@EXAMPLE.COM",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Este e-mail já está em uso.")
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "clara@example.com")

    def test_create_profiles_and_hash_password(self):
        for kind, document in [("volunteer", {"cpf": "11144477735"}),
                               ("organization", {"cnpj": "11444777000161"}), ("", {})]:
            with self.subTest(kind=kind):
                username = kind or "no_profile"
                response = self.client.post(reverse("admin:user_user_add"), {
                    "username": username, "name": "Novo Usuário",
                    "email": f"{username}@example.com", "profile_type": kind,
                    "password1": "New-user-test-739!", "password2": "New-user-test-739!",
                    **document, "_save": "Salvar",
                })
                self.assertEqual(response.status_code, 302,
                                 response.context and response.context["adminform"].form.errors)
                user = User.objects.get(username=username)
                self.assertTrue(user.check_password("New-user-test-739!"))
                if kind:
                    self.assertTrue(hasattr(user, kind))

    def test_creation_requires_document_and_rejects_duplicate_email(self):
        response = self.client.post(reverse("admin:user_user_add"), {
            "username": "new", "name": "Novo", "email": "CLARA@example.com",
            "profile_type": "volunteer", "password1": "New-user-test-739!",
            "password2": "New-user-test-739!",
        })
        self.assertEqual(response.status_code, 200)
        errors = response.context["adminform"].form.errors
        self.assertIn("email", errors)
        self.assertIn("cpf", errors)
        self.assertFalse(User.objects.filter(username="new").exists())

    def test_physical_deletion_blocked(self):
        response = self.client.get(self.url)
        self.assertNotContains(response, 'value="delete_selected"')
        response = self.client.post(reverse("admin:user_user_delete", args=[self.user.pk]), {"post": "yes"})
        self.assertEqual(response.status_code, 403)
        self.action("delete_selected", post="yes")
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())

    def test_deactivate_requires_confirmation_and_reactivate_restores_login(self):
        self.assertIsNotNone(authenticate(email=self.user.email, password="User-test-739!"))
        response = self.action("deactivate_users")
        self.assertContains(response, "Confirmar desativação")
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)
        self.action("deactivate_users", confirm="yes")
        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertIsNone(authenticate(email=self.user.email, password="User-test-739!"))
        self.assertTrue(Volunteer.objects.filter(user=self.user).exists())
        self.action("reactivate_users")
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)
        self.assertIsNotNone(authenticate(email=self.user.email, password="User-test-739!"))

    def test_view_only_staff_cannot_deactivate(self):
        self.user.is_staff = True
        self.user.save()
        self.user.user_permissions.add(Permission.objects.get(codename="view_user"))
        self.client.force_login(self.user)
        response = self.client.get(self.url)
        self.assertNotContains(response, 'value="deactivate_users"')
        self.action("deactivate_users", confirm="yes")
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)

    def test_deactivation_invalidates_existing_admin_access(self):
        self.user.is_staff = True
        self.user.save()
        user_client = Client()
        user_client.force_login(self.user)
        self.assertEqual(user_client.get(reverse("admin:index")).status_code, 200)
        self.action("deactivate_users", confirm="yes")
        response = user_client.get(reverse("admin:index"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("admin:login"), response.url)

    def test_confirmation_preserves_select_across_and_filters(self):
        url = self.url + "?profile_type=volunteer"
        payload = {"action": "deactivate_users", "_selected_action": [self.user.pk],
                   "select_across": "1"}
        response = self.client.post(url, payload)
        self.assertContains(response, 'name="select_across" value="1"')
        self.client.post(url, {**payload, "confirm": "yes"})
        self.user.refresh_from_db()
        self.admin.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertTrue(self.admin.is_active)


from django.db import IntegrityError, transaction
from apps.user.forms import OrganizationSignUpForm, VolunteerSignUpForm


@tag("functional")
class CadastroPersistenciaTests(ScenarioMixin, TestCase):
    """Formulários completos e constraints com banco real, sem simular ORM."""

    @case("TC-S2-US31116-CA32612")
    def test_constraint_auto_seguimento(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Follow.objects.create(follower=self.clara, followed=self.clara)
        self.assertFalse(Follow.objects.filter(follower=self.clara, followed=self.clara).exists())

    @case("TC-S2-US31116-CA32613")
    def test_constraint_seguimento_duplicado(self):
        Follow.objects.create(follower=self.clara, followed=self.casa)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Follow.objects.create(follower=self.clara, followed=self.casa)
        self.assertEqual(Follow.objects.filter(follower=self.clara, followed=self.casa).count(), 1)


def signup_validation_test(kind, variation, overrides, field):
    identifier = "SPEC-S1-US31140-validacoes-cadastro" if kind == "volunteer" else "SPEC-S2-US31141-validacoes-cadastro"
    @case(identifier, variation)
    def check(self):
        profile = Volunteer if kind == "volunteer" else Organization
        if kind == "organization" and variation in ("V07", "V08"):
            self.org.cnpj = "11222333000181" if variation == "V07" else "11.222.333/0001-81"
            self.org.save()
        before = (User.objects.count(), profile.objects.count())
        form_class = VolunteerSignUpForm if kind == "volunteer" else OrganizationSignUpForm
        form = form_class(self.signup_data(kind, **overrides))
        self.assertFalse(form.is_valid())
        self.assertIn(field, form.errors)
        self.assertEqual((User.objects.count(), profile.objects.count()), before)
    return check


volunteer_invalid = [
    ({"cpf": "11111111111"}, "cpf"), ({"cpf": "52998224725"}, "cpf"),
    ({"email": "CLARA@EXAMPLE.COM"}, "email"), ({"username": ""}, "username"),
    ({"password2": "diferente"}, "password2"), ({"password1": "123", "password2": "123"}, "password2"),
    ({"name": ""}, "name"), ({"email": "sem-arroba"}, "email"),
]
organization_invalid = [
    ({"cnpj": "11111111111111"}, "cnpj"), ({"cnpj": "11222333000181"}, "cnpj"),
    ({"email": "ONG@EXAMPLE.COM"}, "email"), ({"password2": "diferente"}, "password2"),
    ({"username": ""}, "username"), ({"password1": "123", "password2": "123"}, "password2"),
    ({"cnpj": "11.222.333/0001-81"}, "cnpj"), ({"cnpj": "11222333000181"}, "cnpj"),
]
for kind, invalid in [("volunteer", volunteer_invalid), ("organization", organization_invalid)]:
    for number, (overrides, field) in enumerate(invalid, 1):
        variation = f"V{number:02d}"
        setattr(CadastroPersistenciaTests, f"test_cadastro_{kind}_{variation}", signup_validation_test(kind, variation, overrides, field))
