"""FormMethodMiddleware isolado: requisição montada pela RequestFactory, sem URLs nem views."""

from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase, tag

from apps.core.middleware import FormMethodMiddleware


@tag("unit")
class FormMethodMiddlewareTests(SimpleTestCase):
    factory = RequestFactory()

    def process(self, request):
        seen = {}

        def get_response(received):
            seen["method"] = received.method
            seen["csrf"] = received.META.get("HTTP_X_CSRFTOKEN")
            return HttpResponse()

        FormMethodMiddleware(get_response)(request)
        return seen

    def test_post_com_method_delete_vira_delete_e_repassa_o_csrf(self):
        request = self.factory.post("/", {"_method": "DELETE", "csrfmiddlewaretoken": "token-do-form"})
        self.assertEqual(self.process(request), {"method": "DELETE", "csrf": "token-do-form"})

    def test_method_em_minusculas_e_normalizado(self):
        request = self.factory.post("/", {"_method": "patch", "csrfmiddlewaretoken": "abc"})
        self.assertEqual(self.process(request)["method"], "PATCH")

    def test_put_tambem_e_aceito(self):
        self.assertEqual(self.process(self.factory.post("/", {"_method": "PUT"}))["method"], "PUT")

    def test_metodo_nao_permitido_mantem_post_sem_mexer_no_csrf(self):
        request = self.factory.post("/", {"_method": "GET", "csrfmiddlewaretoken": "abc"})
        self.assertEqual(self.process(request), {"method": "POST", "csrf": None})

    def test_post_sem_method_continua_post(self):
        self.assertEqual(self.process(self.factory.post("/", {"title": "x"}))["method"], "POST")

    def test_get_nao_e_convertido(self):
        self.assertEqual(self.process(self.factory.get("/", {"_method": "DELETE"}))["method"], "GET")
