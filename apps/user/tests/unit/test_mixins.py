"""AnonymousRequiredMixin isolado em uma view mínima, sem URLs do projeto."""

from django.contrib.auth.models import AnonymousUser
from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase, tag
from django.urls import reverse
from django.views import View

from apps.user.mixins import AnonymousRequiredMixin
from apps.user.models import User


class SignupPage(AnonymousRequiredMixin, View):
    def get(self, request):
        return HttpResponse("cadastro")


@tag("unit")
class AnonymousRequiredMixinTests(SimpleTestCase):
    def get(self, view, user):
        request = RequestFactory().get("/cadastro/")
        request.user = user
        return view.as_view()(request)

    def test_anonimo_acessa_a_pagina(self):
        self.assertEqual(self.get(SignupPage, AnonymousUser()).content, b"cadastro")

    def test_autenticado_vai_para_o_destino_apos_login(self):
        response = self.get(SignupPage, User(username="clara"))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("core:home"))

    def test_destino_pode_ser_definido_pela_view(self):
        view = type("LoginPage", (SignupPage,), {"redirect_to": "social:feed"})
        self.assertEqual(self.get(view, User(username="clara")).url, reverse("social:feed"))
