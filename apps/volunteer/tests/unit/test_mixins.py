from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory, SimpleTestCase

from apps.user.models import User
from apps.volunteer.mixins import VolunteerRequiredMixin
from apps.volunteer.models import Volunteer


class VolunteerRequiredMixinTests(SimpleTestCase):
    def test_user_with_volunteer_profile_passes_permission_check(self):
        user = User(name="Ana Silva")
        volunteer = Volunteer(user=user)
        request = RequestFactory().get("/")
        request.user = volunteer.user
        mixin = VolunteerRequiredMixin()
        mixin.request = request

        resultado = mixin.test_func()

        self.assertTrue(resultado)

    def test_user_without_volunteer_profile_fails_permission_check(self):
        request = RequestFactory().get("/")
        request.user = User(name="Ana Silva")
        mixin = VolunteerRequiredMixin()
        mixin.request = request

        resultado = mixin.test_func()

        self.assertFalse(resultado)

    def test_anonymous_user_fails_permission_check(self):
        request = RequestFactory().get("/")
        request.user = AnonymousUser()
        mixin = VolunteerRequiredMixin()
        mixin.request = request

        resultado = mixin.test_func()

        self.assertFalse(resultado)
