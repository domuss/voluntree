from django.test import TestCase
from ...models import Subscription, Volunteer
from apps.organization.models import Event
from apps.user.models import User


class SubscriptionTestCase(TestCase):

    def test_volunteer_subscribe_event(self):
        user = User.objects.create()
        volunteer = Volunteer.objects.create()
        event = Event.objects.create()
        subscription = Subscription.objects.create(Volunteer = volunteer, Event = event)

        self.assertEqual(subscription.Event, event)
        self.assertEqual(subscription.volunteer, volunteer)




