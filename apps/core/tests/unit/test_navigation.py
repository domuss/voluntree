from django.template import Context, Template
from django.test import RequestFactory, SimpleTestCase, override_settings, tag
from django.urls import reverse

from apps.core.templatetags.navigation import back_url


@tag("unit")
@override_settings(ALLOWED_HOSTS=["testserver"])
class BackUrlTests(SimpleTestCase):
    def target(self, referrer="", path="/event/mutirao/details/", secure=False):
        request = RequestFactory().get(path, HTTP_REFERER=referrer, secure=secure)
        return back_url({"request": request}, "core:home")

    def test_retorna_origem_interna_com_busca_filtro_pagina_e_fragmento(self):
        path = "/event/list/my?q=doacao&open=true&page=3#eventos"
        self.assertEqual(self.target("http://testserver" + path), path)
        self.assertEqual(self.target(path), path)

    def test_acesso_direto_e_referencia_para_a_propria_pagina_usam_fallback(self):
        for referrer in ("", "/event/mutirao/details/", "http://testserver/event/mutirao/details/?x=1"):
            self.assertEqual(self.target(referrer), reverse("core:home"))
        self.assertEqual(back_url({}, "event:event_details", "mutirao"), "/event/mutirao/details/")

    def test_urls_externas_invalidas_ou_disfarcadas_nao_viram_destino(self):
        for referrer in (
            "https://externo.example/path", "//externo.example/path", "javascript:alert(1)",
            "http://testserver@externo.example/path", "http://[invalido",
            "http://testserver//externo.example/path", "http://testserver/\\externo.example/path",
        ):
            with self.subTest(referrer=referrer):
                self.assertEqual(self.target(referrer), reverse("core:home"))

    def test_https_nao_retorna_para_origem_http(self):
        self.assertEqual(self.target("http://testserver/feed/", secure=True), reverse("core:home"))
        self.assertEqual(self.target("https://testserver/feed/?page=2", secure=True), "/feed/?page=2")

    def test_tag_escapa_parametros_no_html(self):
        request = RequestFactory().get("/event/mutirao/details/", HTTP_REFERER='http://testserver/feed/?q="&page=2')
        rendered = Template('{% load navigation %}<a href="{% back_url "core:home" %}">Voltar</a>').render(Context({"request": request}))
        self.assertIn('href="/feed/?q=&quot;&amp;page=2"', rendered)
