"""Regras de voluntário isoladas: sem banco nem requisição HTTP."""

from types import SimpleNamespace

from django.test import SimpleTestCase, tag

from apps.core.tests import T0
from apps.volunteer.mixins import VolunteerRequiredMixin
from apps.volunteer.models import Subscription


@tag("unit")
class VolunteerUnitTests(SimpleTestCase):
    def test_presenca_depende_do_horario_registrado(self):
        """TC-S2-US32680-CA32621: presença deriva de showed_up_at."""
        subscription = Subscription(showed_up_at=None)
        self.assertIs(subscription.showed_up, False)
        subscription.showed_up_at = T0
        self.assertIs(subscription.showed_up, True)

    def test_permissao_aceita_usuario_com_perfil_voluntario(self):
        mixin = VolunteerRequiredMixin()
        mixin.request = SimpleNamespace(user=SimpleNamespace(volunteer=object()))
        self.assertTrue(mixin.test_func())

    def test_permissao_recusa_usuario_sem_perfil_voluntario(self):
        mixin = VolunteerRequiredMixin()
        mixin.request = SimpleNamespace(user=SimpleNamespace())
        self.assertFalse(mixin.test_func())
