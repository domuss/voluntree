from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.conf import settings
from django.http import Http404


class AccountAdapter(DefaultAccountAdapter):
    def save_user(self, request, user, form, commit=True):
        user = super().save_user(request, user, form, commit=False)
        user.name = form.cleaned_data["name"]
        if commit:
            user.save()
        return user


class SocialAccountAdapter(DefaultSocialAccountAdapter):
    def list_apps(self, request, provider=None, client_id=None):
        # Bloqueia também configurações antigas do Google no admin.
        return [
            app for app in super().list_apps(request, provider, client_id)
            if app.provider != "google" or settings.GOOGLE_LOGIN_ENABLED
        ]

    def get_provider(self, request, provider, client_id=None):
        if provider == "google" and not settings.GOOGLE_LOGIN_ENABLED:
            raise Http404("Login com Google não está habilitado.")
        return super().get_provider(request, provider, client_id)

    def populate_user(self, request, sociallogin, data):
        user = super().populate_user(request, sociallogin, data)
        user.name = data.get("name") or " ".join(
            value for value in [data.get("first_name"), data.get("last_name")] if value
        )
        return user

    def get_signup_form_initial_data(self, sociallogin):
        initial = super().get_signup_form_initial_data(sociallogin)
        initial["name"] = sociallogin.user.name
        initial["profile_type"] = self.request.session.get("signup_profile_type", "")
        return initial
