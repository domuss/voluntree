"""Fluxos HTTP reais do allauth; somente as respostas externas são simuladas."""
import re
from urllib.parse import parse_qs, urlsplit
from unittest.mock import patch

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount, SocialApp, SocialToken
from django.conf import settings
from django.core import mail
from django.db import IntegrityError
from django.test import Client, TestCase, override_settings, tag
from django.urls import reverse
from requests import RequestException

from apps.core.tests import PASSWORD, ScenarioMixin
from apps.organization.models import Organization
from apps.user.models import User
from apps.volunteer.models import Volunteer


GOOGLE_PROVIDERS = {
    "google": {
        "APPS": [{"client_id": "google-test", "secret": "test-secret", "key": ""}],
        "SCOPE": ["profile", "email"],
        "AUTH_PARAMS": {"access_type": "online"},
        "OAUTH_PKCE_ENABLED": True,
    }
}


@tag("functional")
@override_settings(GOOGLE_LOGIN_ENABLED=True, SOCIALACCOUNT_PROVIDERS=GOOGLE_PROVIDERS)
class AllauthFlowsTests(ScenarioMixin, TestCase):
    def begin(self, **params):
        response = self.client.post(reverse("google_login"), params)
        self.assertEqual(response.status_code, 302)
        query = parse_qs(urlsplit(response.url).query)
        self.assertEqual(query["client_id"], ["google-test"])
        self.assertIn("code_challenge", query)
        return query["state"][0]

    def callback(self, uid="new-google", email="novo@example.com", verified=True, **params):
        state = self.begin(**params)
        data = {"sub": uid, "email": email, "email_verified": verified,
                "name": "José do Google", "given_name": "José", "family_name": "do Google"}
        with patch("allauth.socialaccount.providers.oauth2.client.OAuth2Client.get_access_token",
                   return_value={"access_token": "fake-token", "token_type": "Bearer"}), \
             patch("allauth.socialaccount.providers.google.views.GoogleOAuth2Adapter._fetch_user_info", return_value=data):
            return self.client.get(reverse("google_callback"), {"code": "fake-code", "state": state})

    def social_data(self, kind="volunteer", **extra):
        data = self.signup_data(kind)
        data.pop("password1")
        data.pop("password2")
        data.update(profile_type=kind, name="José Revisado", **extra)
        return data

    def login_local(self, user=None):
        user = user or self.clara
        response = self.client.post(reverse("user:login"), {"login": user.email, "password": PASSWORD})
        self.assertEqual(response.status_code, 302)

    def test_single_backend_and_local_routes_use_allauth(self):
        self.assertEqual(settings.AUTHENTICATION_BACKENDS,
                         ["allauth.account.auth_backends.AuthenticationBackend"])
        self.login_local()
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.clara.pk)
        self.assertEqual(self.client.session["_auth_user_backend"], settings.AUTHENTICATION_BACKENDS[0])
        self.assertContains(self.client.get(reverse("socialaccount_connections")), "Contas conectadas")

    def test_provider_buttons_on_login_and_both_signups(self):
        for name in ["user:login", "account_login", "user:signup_volunteer", "user:signup_organization"]:
            with self.subTest(name=name):
                page = self.client.get(reverse(name))
                self.assertContains(page, "Continuar com Google")
                self.assertContains(page, 'method="post"')
                self.assertContains(page, reverse("google_login"))
                self.assertContains(page, "google-auth-button")
                self.assertContains(page, "user/google-g.png")
                self.assertContains(page, "user/auth.css")

    def test_first_access_requires_signup_and_presets_name_and_profile(self):
        self.client.get(reverse("user:signup_organization"))
        before = User.objects.count()
        response = self.callback()
        self.assertRedirects(response, reverse("socialaccount_signup"))
        self.assertEqual(User.objects.count(), before)
        page = self.client.get(reverse("socialaccount_signup"))
        self.assertEqual(page.context["form"].initial["name"], "José do Google")
        self.assertEqual(page.context["form"].initial["profile_type"], "organization")
        self.assertNotContains(page, 'name="password1"')

    def test_social_volunteer_created_once_with_reviewed_name_and_unusable_password(self):
        self.callback(next=reverse("social:feed"))
        response = self.client.post(reverse("socialaccount_signup"), self.social_data())
        self.assertRedirects(response, reverse("social:feed"))
        user = User.objects.get(email="novo@example.com")
        self.assertEqual(user.name, "José Revisado")
        self.assertFalse(user.has_usable_password())
        self.assertTrue(Volunteer.objects.filter(user=user, cpf="93541134780").exists())
        self.assertFalse(Organization.objects.filter(user=user).exists())
        self.assertTrue(EmailAddress.objects.get(user=user).verified)
        self.assertEqual(SocialAccount.objects.get(user=user).uid, "new-google")
        self.assertFalse(SocialToken.objects.exists())
        self.client.logout()
        self.callback()
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)
        self.assertEqual(SocialAccount.objects.filter(user=user).count(), 1)

    def test_unverified_email_is_not_marked_verified(self):
        self.callback(verified=False)
        self.client.post(reverse("socialaccount_signup"), self.social_data())
        self.assertFalse(EmailAddress.objects.get(email="novo@example.com").verified)

    def test_missing_provider_email_must_be_completed(self):
        self.callback(email="", verified=False)
        data = self.social_data()
        data["email"] = ""
        response = self.client.post(reverse("socialaccount_signup"), data)
        self.assertIn("email", response.context["form"].errors)
        self.assertFalse(User.objects.filter(username="novo").exists())

    def test_social_organization_requires_cnpj_and_creates_correct_profile(self):
        self.callback()
        response = self.client.post(reverse("socialaccount_signup"), self.social_data("organization"))
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(email="novo@example.com")
        self.assertEqual(Organization.objects.get(user=user).cnpj, "12.345.678/0001-95")
        self.assertFalse(Volunteer.objects.filter(user=user).exists())

    def test_social_profile_and_document_validations(self):
        self.callback()
        for extra in [dict(profile_type=""), dict(cpf=""), dict(cpf="11111111111"),
                      dict(cpf="52998224725"), dict(username=""), dict(name=""),
                      dict(cnpj="12345678000195")]:
            with self.subTest(extra=extra):
                data = self.social_data()
                data.update(extra)
                response = self.client.post(reverse("socialaccount_signup"), data)
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.context["form"].errors)
                self.assertFalse(User.objects.filter(email="novo@example.com").exists())
                self.assertFalse(SocialAccount.objects.exists())

    def test_duplicate_email_does_not_login_or_connect_even_if_verified(self):
        self.callback(email=self.clara.email)
        response = self.client.post(reverse("socialaccount_signup"), self.social_data())
        self.assertContains(response, "Contas conectadas para vincular")
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertFalse(SocialAccount.objects.exists())
        self.assertEqual(User.objects.filter(email=self.clara.email).count(), 1)

    def test_provider_email_cannot_be_replaced_by_post(self):
        self.callback(email=self.clara.email)
        response = self.client.post(reverse("socialaccount_signup"), self.social_data())
        self.assertIn("email", response.context["form"].errors)
        self.assertFalse(User.objects.filter(email="novo@example.com").exists())

    def test_failed_profile_creation_rolls_back_user_email_and_social_account(self):
        self.callback()
        with patch("apps.user.forms.Volunteer.objects.create", side_effect=IntegrityError("conflict")):
            with self.assertRaises(IntegrityError):
                self.client.post(reverse("socialaccount_signup"), self.social_data())
        self.assertFalse(User.objects.filter(email="novo@example.com").exists())
        self.assertFalse(EmailAddress.objects.filter(email="novo@example.com").exists())
        self.assertFalse(SocialAccount.objects.exists())

    def test_generic_local_signup_cannot_bypass_profile_and_document(self):
        response = self.client.post(reverse("account_signup"), self.signup_data())
        self.assertEqual(response.status_code, 200)
        self.assertIn("profile_type", response.context["form"].errors)
        self.assertFalse(User.objects.filter(email="novo@example.com").exists())
        data = self.signup_data()
        data["profile_type"] = "volunteer"
        response = self.client.post(reverse("account_signup"), data)
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(email="novo@example.com")
        self.assertTrue(Volunteer.objects.filter(user=user).exists())
        self.assertFalse(EmailAddress.objects.get(user=user).verified)

    def test_local_signup_preserves_next_and_rolls_back_on_profile_error(self):
        data = self.signup_data()
        url = reverse("user:signup_volunteer")
        with patch("apps.user.forms.Volunteer.objects.create", side_effect=IntegrityError("conflict")):
            with self.assertRaises(IntegrityError):
                self.client.post(url, data)
        self.assertFalse(User.objects.filter(email="novo@example.com").exists())
        self.assertFalse(EmailAddress.objects.filter(email="novo@example.com").exists())
        data["next"] = reverse("social:feed")
        self.assertRedirects(self.client.post(url, data), reverse("social:feed"))

    def test_local_signup_profile_is_defined_by_route(self):
        data = self.signup_data()
        data.update(profile_type="organization", cnpj="12345678000195")
        self.client.post(reverse("user:signup_volunteer"), data)
        user = User.objects.get(email="novo@example.com")
        self.assertTrue(Volunteer.objects.filter(user=user).exists())
        self.assertFalse(Organization.objects.filter(user=user).exists())

    def test_authenticated_connect_requires_reauthentication_and_preserves_profile(self):
        self.login_local()
        response = self.callback(email="other-google@example.com", process="connect")
        self.assertRedirects(response, reverse("account_reauthenticate"))
        self.assertFalse(SocialAccount.objects.exists())
        page = self.client.get(reverse("account_reauthenticate"))
        self.assertContains(page, 'name="password"')
        response = self.client.post(reverse("account_reauthenticate"), {"password": PASSWORD})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(SocialAccount.objects.get().user_id, self.clara.pk)
        self.clara.refresh_from_db()
        self.assertEqual(self.clara.email, "clara@example.com")
        self.assertEqual(self.clara.name, "Clara Almeida")
        self.assertTrue(hasattr(self.clara, "volunteer"))

    def test_cannot_connect_identity_of_other_user(self):
        SocialAccount.objects.create(user=self.joao, provider="google", uid="owned")
        self.login_local()
        self.client.post(reverse("account_reauthenticate"), {"password": PASSWORD})
        self.callback(uid="owned", process="connect")
        self.assertEqual(SocialAccount.objects.get(uid="owned").user_id, self.joao.pk)
        self.assertFalse(SocialAccount.objects.filter(user=self.clara).exists())

    def test_anonymous_connect_does_not_create_account(self):
        response = self.callback(process="connect")
        self.assertRedirects(response, reverse("socialaccount_connections"), fetch_redirect_response=False)
        self.assertFalse(SocialAccount.objects.exists())
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_connections_private_and_do_not_show_other_user_accounts(self):
        private = reverse("socialaccount_connections")
        self.assertRedirects(self.client.get(private), reverse("user:login") + "?next=" + private)
        SocialAccount.objects.create(user=self.joao, provider="google", uid="owned", extra_data={"name": "Outra identidade"})
        self.login_local()
        response = self.client.get(private)
        self.assertContains(response, "Você ainda não tem contas conectadas")
        self.assertNotContains(response, "Outra identidade")
        self.assertContains(self.client.get(reverse("user:profile", args=[self.clara.pk])), private)

    def test_connected_google_is_hidden_only_from_connection_options(self):
        self.login_local()
        private = reverse("socialaccount_connections")
        self.assertContains(self.client.get(private), "Conectar Google")
        account = SocialAccount.objects.create(user=self.clara, provider="google", uid="owned")
        page = self.client.get(private)
        self.assertContains(page, "Desconectar")
        self.assertNotContains(page, "Conectar Google")
        self.assertNotContains(page, 'aria-label="Acesso por provedor"')
        self.client.logout()
        self.assertContains(self.client.get(reverse("user:login")), "Continuar com Google")
        self.login_local()
        self.client.post(reverse("account_reauthenticate"), {"password": PASSWORD})
        self.client.post(private, {"account": account.pk})
        self.assertContains(self.client.get(private), "Conectar Google")

    def test_social_signup_profile_controls_preserve_selection_after_validation_error(self):
        self.client.get(reverse("user:signup_organization"))
        self.callback()
        page = self.client.get(reverse("socialaccount_signup"))
        self.assertContains(page, "data-profile-signup")
        self.assertContains(page, 'data-profile-document="volunteer"')
        self.assertContains(page, 'data-profile-document="organization"')
        self.assertContains(page, "user/signup-profile.js")
        data = self.social_data("organization")
        data["cnpj"] = ""
        response = self.client.post(reverse("socialaccount_signup"), data)
        self.assertEqual(response.context["form"]["profile_type"].value(), "organization")
        self.assertIn("cnpj", response.context["form"].errors)
        data["cnpj"] = "12345678000195"
        data["cpf"] = "93541134780"
        response = self.client.post(reverse("socialaccount_signup"), data)
        self.assertIn("cpf", response.context["form"].errors)
        self.assertFalse(User.objects.filter(email="novo@example.com").exists())

    def test_cannot_disconnect_another_user_account(self):
        account = SocialAccount.objects.create(user=self.joao, provider="google", uid="owned")
        self.login_local()
        response = self.client.post(reverse("socialaccount_connections"), {"account": account.pk})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(SocialAccount.objects.filter(pk=account.pk).exists())

    def test_disconnect_password_account_after_reauthentication(self):
        account = SocialAccount.objects.create(user=self.clara, provider="google", uid="owned")
        self.login_local()
        response = self.client.post(reverse("socialaccount_connections"), {"account": account.pk})
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("account_reauthenticate"), response.url)
        response = self.client.post(reverse("account_reauthenticate"), {
            "password": PASSWORD, "next": reverse("socialaccount_connections"),
        })
        self.assertEqual(response.status_code, 302)
        self.assertFalse(SocialAccount.objects.filter(pk=account.pk).exists())

    def test_cannot_disconnect_last_identity_without_password(self):
        self.clara.set_unusable_password()
        self.clara.save()
        account = SocialAccount.objects.create(user=self.clara, provider="google", uid="owned")
        self.client.force_login(self.clara)
        response = self.client.post(reverse("socialaccount_connections"), {"account": account.pk})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].non_field_errors())
        self.assertTrue(SocialAccount.objects.filter(pk=account.pk).exists())

    def test_social_only_account_can_connect_after_email_code_reauthentication(self):
        self.callback()
        self.client.post(reverse("socialaccount_signup"), self.social_data())
        user = User.objects.get(email="novo@example.com")
        response = self.callback(uid="another-google", email="another@example.com", process="connect")
        self.assertRedirects(response, reverse("account_request_reauthentication_code"))
        self.assertEqual(SocialAccount.objects.filter(user=user).count(), 1)
        page = self.client.get(reverse("account_request_reauthentication_code"))
        form = page.context["form"]
        data = {"recipient": list(form.fields["recipient"].choices)[0][0]}
        response = self.client.post(reverse("account_request_reauthentication_code"), data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(mail.outbox), 1)
        code = re.search(r"(?m)^[A-Z0-9-]{8,11}$", mail.outbox[0].body).group()
        response = self.client.post(reverse("account_confirm_reauthentication_code"), {"code": code})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(SocialAccount.objects.filter(user=user, uid="another-google").exists())
        user.refresh_from_db()
        self.assertEqual(user.email, "novo@example.com")
        self.assertFalse(user.has_usable_password())

    def test_inactive_user_cannot_login_by_password_or_google(self):
        SocialAccount.objects.create(user=self.clara, provider="google", uid="inactive")
        self.clara.is_active = False
        self.clara.save()
        self.client.post(reverse("user:login"), {"login": self.clara.email, "password": PASSWORD})
        self.assertNotIn("_auth_user_id", self.client.session)
        response = self.callback(uid="inactive", email=self.clara.email)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertIn(response.status_code, [200, 302])

    def test_csrf_and_get_do_not_initiate_oauth(self):
        client = Client(enforce_csrf_checks=True)
        page = client.get(reverse("google_login"))
        self.assertEqual(page.status_code, 200)
        self.assertEqual(client.post(reverse("google_login")).status_code, 403)
        self.assertFalse(SocialAccount.objects.exists())

    def test_invalid_state_cancelled_and_provider_error(self):
        response = self.client.get(reverse("google_callback"), {"code": "fake", "state": "invalid"})
        self.assertContains(response, "Não foi possível autenticar", status_code=401)
        state = self.begin()
        response = self.client.get(reverse("google_callback"), {"error": "access_denied", "state": state})
        self.assertRedirects(response, reverse("socialaccount_login_cancelled"))
        self.assertContains(self.client.get(response.url), "Acesso cancelado")
        state = self.begin()
        with patch("allauth.socialaccount.providers.oauth2.client.OAuth2Client.get_access_token", side_effect=RequestException):
            response = self.client.get(reverse("google_callback"), {"code": "fake", "state": state})
        self.assertContains(response, "Não foi possível autenticar", status_code=401)
        self.assertFalse(SocialAccount.objects.exists())

    def test_external_next_rejected_for_password_and_social_login(self):
        response = self.client.post(reverse("user:login"), {"login": self.clara.email, "password": PASSWORD,
                                                          "next": "https://evil.example/"})
        self.assertEqual(response.url, reverse("core:home"))
        self.client.logout()
        SocialAccount.objects.create(user=self.clara, provider="google", uid="owned")
        response = self.callback(uid="owned", email=self.clara.email, next="https://evil.example/")
        self.assertEqual(response.url, reverse("core:home"))

    def test_admin_login_uses_allauth_and_rejects_non_staff(self):
        url = reverse("admin:index")
        response = self.client.get(reverse("admin:login"))
        self.assertIn(reverse("user:login"), response.url)
        self.login_local(self.admin)
        self.assertEqual(self.client.get(url).status_code, 200)
        self.client.logout()
        self.login_local()
        self.assertEqual(self.client.get(reverse("admin:login")).status_code, 403)

    @override_settings(GOOGLE_LOGIN_ENABLED=False)
    def test_disabled_google_hidden_and_direct_urls_blocked_even_with_socialapp(self):
        SocialApp.objects.create(provider="google", name="Google antigo", client_id="old", secret="old")
        self.assertNotContains(self.client.get(reverse("user:login")), "Continuar com Google")
        self.assertEqual(self.client.post(reverse("google_login")).status_code, 404)
        self.assertEqual(self.client.get(reverse("google_callback")).status_code, 404)

    def test_shared_provider_component_is_not_google_specific(self):
        from allauth.socialaccount.providers.google.provider import GoogleProvider
        class OtherProvider(GoogleProvider):
            name = "Outro provedor"
        app = SocialApp(provider="google", client_id="other-test", secret="test")
        with patch("apps.user.adapters.SocialAccountAdapter.list_providers", return_value=[OtherProvider(request=None, app=app)]):
            self.assertContains(self.client.get(reverse("user:login")), "Continuar com Outro provedor")
