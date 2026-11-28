"""Configuração por ambiente sem credenciais reais nem acesso ao banco."""
import os
from pathlib import Path
import runpy
from unittest.mock import patch

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase, tag


@tag("unit")
class SocialSettingsTests(SimpleTestCase):
    def load_settings(self, enabled, client_id="", secret=""):
        with patch.dict(os.environ, {
            "GOOGLE_LOGIN_ENABLED": enabled,
            "GOOGLE_CLIENT_ID": client_id,
            "GOOGLE_CLIENT_SECRET": secret,
        }):
            return runpy.run_path(str(Path(settings.BASE_DIR) / "config/settings.py"))

    def test_google_disabled_needs_no_credentials(self):
        self.assertEqual(self.load_settings("False")["SOCIALACCOUNT_PROVIDERS"], {})

    def test_enabled_google_requires_both_credentials(self):
        for client_id, secret in [("", ""), ("test-id", ""), ("", "test-secret")]:
            with self.subTest(client_id=client_id, has_secret=bool(secret)):
                with self.assertRaisesMessage(ImproperlyConfigured, "GOOGLE_LOGIN_ENABLED exige"):
                    self.load_settings("True", client_id, secret)

    def test_enabled_google_uses_settings_based_configuration(self):
        config = self.load_settings("True", "test-id", "test-secret")
        google = config["SOCIALACCOUNT_PROVIDERS"]["google"]
        self.assertEqual(google["APPS"][0]["client_id"], "test-id")
        self.assertEqual(google["SCOPE"], ["profile", "email"])
        self.assertTrue(google["OAUTH_PKCE_ENABLED"])
        self.assertEqual(google["AUTH_PARAMS"]["access_type"], "online")
        self.assertFalse(config["SOCIALACCOUNT_EMAIL_AUTHENTICATION"])
        self.assertFalse(config["SOCIALACCOUNT_STORE_TOKENS"])
