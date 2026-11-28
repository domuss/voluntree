"""Entrega de estáticos coletados com DEBUG=False, sem runserver nem banco."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip

from django.conf import settings
from django.core.management import call_command
from django.test import SimpleTestCase, override_settings, tag


@tag("functional")
class ProductionStaticFilesTests(SimpleTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.static_root = cls.enterClassContext(TemporaryDirectory(prefix="voluntree-static-test-"))
        cls.enterClassContext(override_settings(
            DEBUG=False,
            STATIC_ROOT=cls.static_root,
            WHITENOISE_AUTOREFRESH=False,
            WHITENOISE_USE_FINDERS=False,
        ))
        call_command("collectstatic", interactive=False, verbosity=0)

    def content(self, response):
        try:
            return b"".join(response.streaming_content) if response.streaming else response.content
        finally:
            response.close()

    def test_anonymous_receives_css_logo_and_scripts_without_login(self):
        assets = {
            "user/auth.css": ("text/css", "apps/user/static/user/auth.css"),
            "user/google-g.png": ("image/png", "apps/user/static/user/google-g.png"),
            "user/signup-profile.js": ("text/javascript", "apps/user/static/user/signup-profile.js"),
            "core/navigation.js": ("text/javascript", "apps/core/static/core/navigation.js"),
        }
        for name, (content_type, source) in assets.items():
            with self.subTest(asset=name):
                self.assertTrue(Path(self.static_root, name).is_file())
                response = self.client.get(settings.STATIC_URL + name)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response["Content-Type"].split(";")[0], content_type)
                self.assertNotIn("Location", response)
                self.assertEqual(self.content(response), (settings.BASE_DIR / source).read_bytes())

    def test_css_supports_gzip_cache_and_conditional_requests(self):
        path = settings.STATIC_URL + "user/auth.css"
        response = self.client.get(path, HTTP_ACCEPT_ENCODING="gzip")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Encoding"], "gzip")
        self.assertIn("public", response["Cache-Control"])
        self.assertEqual(
            gzip.decompress(self.content(response)),
            (settings.BASE_DIR / "apps/user/static/user/auth.css").read_bytes(),
        )
        cached = self.client.get(path, HTTP_IF_NONE_MATCH=response["ETag"])
        self.assertEqual(cached.status_code, 304)
        cached.close()

    def test_head_and_admin_static_assets_are_available(self):
        for name in ["user/google-g.png", "admin/css/base.css"]:
            with self.subTest(asset=name):
                response = self.client.head(settings.STATIC_URL + name)
                self.assertEqual(response.status_code, 200)
                self.assertGreater(int(response["Content-Length"]), 0)
                self.assertEqual(self.content(response), b"")

    def test_unknown_static_file_remains_not_found(self):
        response = self.client.get(settings.STATIC_URL + "user/does-not-exist.css")
        self.assertEqual(response.status_code, 404)

    def test_application_routes_still_require_authentication(self):
        response = self.client.get("/event/list/")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response["Location"].startswith("/user/login/?next="))
