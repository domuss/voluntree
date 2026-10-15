from django.test import SimpleTestCase

from apps.user.models import User
from apps.volunteer.models import Volunteer


class VolunteerTests(SimpleTestCase):
    def test_str_returns_user_name(self):
        user = User(name="Ana Silva")
        volunteer = Volunteer(user=user)

        resultado = str(volunteer)

        self.assertEqual(resultado, "Ana Silva")
