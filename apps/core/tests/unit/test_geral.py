"""Inspeção local de configuração; não provisiona nem escreve no GitHub."""

from pathlib import Path
import subprocess
import tomllib
from urllib.parse import urlsplit

from django.test import SimpleTestCase, tag
from apps.core.tests import case


from django.conf import settings

ROOT = settings.BASE_DIR


@tag("unit")
class ConfiguracaoTests(SimpleTestCase):
    @case("TC-S1-US31147-repositorio")
    def test_repositorio(self):
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()
        self.assertEqual(git("rev-parse", "--is-inside-work-tree"), "true")
        origin = git("remote", "get-url", "origin").removesuffix(".git")
        url = urlsplit(origin)
        if url.scheme in ("http", "https"):
            # A conta informada no remote (https://conta@github.com/...) não muda o repositório.
            origin = f"{url.scheme}://{url.hostname}{url.path}"
        self.assertIn(origin, (
            "https://github.com/domuss/voluntree", "git@github.com:domuss/voluntree",
            "ssh://git@github.com/domuss/voluntree",
        ))
        self.assertRegex(git("rev-parse", "HEAD"), r"^[0-9a-f]{40}$")

    def assert_tracked_readable(self, filename):
        data = (ROOT / filename).read_text(encoding="utf-8")
        self.assertTrue(data.strip())
        subprocess.run(["git", "ls-files", "--error-unmatch", filename], cwd=ROOT, check=True, capture_output=True)
        return data

    @case("TC-S1-US32151-CA32146")
    def test_pyproject(self):
        parsed = tomllib.loads(self.assert_tracked_readable("pyproject.toml"))
        self.assertEqual(parsed["project"]["name"], "voluntree")

    @case("TC-S1-US32151-CA32149")
    def test_python_version(self):
        self.assertRegex(self.assert_tracked_readable(".python-version").strip(), r"^3\.\d+(\.\d+)?$")

    @case("TC-S1-US32151-CA32150")
    def test_uv_lock(self):
        parsed = tomllib.loads(self.assert_tracked_readable("uv.lock"))
        self.assertTrue(parsed["package"])


    def test_arquivos_de_configuracao_do_projeto_existem(self):
        """Regressão de ProjectConfigurationTests, agora em core."""
        self.assertTrue((ROOT / "pyproject.toml").is_file())
        self.assertTrue((ROOT / ".python-version").is_file())
        self.assertTrue((ROOT / "uv.lock").is_file())
