from django.test import SimpleTestCase
from django.utils import timezone

from apps.organization.models import Event
from apps.user.models import User
from apps.volunteer.models import Subscription, Volunteer


class SubscriptionTests(SimpleTestCase):
    def test_showed_up_without_date_returns_false(self):
        # Preparar
        subscription = Subscription(showed_up_at=None)
        # Agir
        resultado = subscription.showed_up
        # Verificar
        self.assertFalse(resultado)

    def test_showed_up_with_date_returns_true(self):
        subscription = Subscription(showed_up_at=timezone.now())

        resultado = subscription.showed_up

        self.assertTrue(resultado)

    def test_str_contains_event_and_volunteer(self):
        user = User(name="Ana Silva")
        volunteer = Volunteer(user=user)
        event = Event(title="Mutirão solidário")
        subscription = Subscription(volunteer=volunteer, event=event)

        resultado = str(subscription)

        self.assertEqual(resultado, "Mutirão solidário - Ana Silva")
