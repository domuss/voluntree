from types import SimpleNamespace

from django.test import SimpleTestCase

from apps.user.templatetags.social_accounts import exclude_connected


class AvailableProvidersTests(SimpleTestCase):
    def test_excludes_connected_provider_and_keeps_other_options_in_order(self):
        google = SimpleNamespace(sub_id="google")
        github = SimpleNamespace(sub_id="github")
        microsoft = SimpleNamespace(sub_id="microsoft")
        accounts = [SimpleNamespace(provider="google"), SimpleNamespace(provider="google")]
        self.assertEqual(exclude_connected([google, github, microsoft], accounts), [github, microsoft])

    def test_preserves_different_openid_connect_provider_ids(self):
        acme = SimpleNamespace(id="openid_connect", sub_id="acme")
        other = SimpleNamespace(id="openid_connect", sub_id="other")
        self.assertEqual(exclude_connected([acme, other], [SimpleNamespace(provider="acme")]), [other])

    def test_no_connections_keeps_all_available_providers(self):
        providers = [SimpleNamespace(sub_id="google")]
        self.assertEqual(exclude_connected(providers, []), providers)
