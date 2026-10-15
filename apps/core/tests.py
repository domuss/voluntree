from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.organization.models import Event, Organization
from apps.user.models import User
from apps.volunteer.models import Subscription, Volunteer


class ProfileNavigationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.organization_user = User.objects.create_user(
            username="ong", email="ong@example.com", name="ONG"
        )
        organization = Organization.objects.create(
            user=cls.organization_user, cnpj="11.222.333/0001-81"
        )
        cls.volunteer_user = User.objects.create_user(
            username="volunteer", email="volunteer@example.com", name="Voluntário"
        )
        cls.volunteer = Volunteer.objects.create(
            user=cls.volunteer_user, cpf="529.982.247-25"
        )
        cls.user_without_profile = User.objects.create_user(
            username="user", email="user@example.com", name="Usuário"
        )
        cls.event = Event.objects.create(
            title="Mutirão", description="Ação solidária", local="Praça",
            event_date=timezone.now() + timedelta(days=7), spots=10, duration=2,
        )
        cls.event.organizers.add(organization)

    def test_navigation_matches_profile_on_shared_pages(self):
        for user, is_organization, is_volunteer in (
            (self.organization_user, True, False),
            (self.volunteer_user, False, True),
            (self.user_without_profile, False, False),
        ):
            self.client.force_login(user)
            for route in ("core:home", "event:list_events", "social:feed"):
                with self.subTest(user=user.username, route=route):
                    response = self.client.get(reverse(route))
                    self.assertContains(response, reverse("event:list_events"))
                    self.assertContains(response, reverse("social:feed"))
                    for link, visible in (
                        ("event:list_my_events", is_organization),
                        ("event:create_event", is_organization),
                        ("volunteer:mySubscriptions", is_volunteer),
                    ):
                        assertion = self.assertContains if visible else self.assertNotContains
                        assertion(response, reverse(link))

    def test_details_actions_match_profile(self):
        for user, is_organization, is_volunteer in (
            (self.organization_user, True, False),
            (self.volunteer_user, False, True),
            (self.user_without_profile, False, False),
        ):
            self.client.force_login(user)
            with self.subTest(user=user.username):
                response = self.client.get(self.event.get_absolute_url())
                for route, visible in (
                    ("event:edit_event", is_organization),
                    ("event:delete_event", is_organization),
                    ("volunteer:subscribe", is_volunteer),
                ):
                    assertion = self.assertContains if visible else self.assertNotContains
                    assertion(response, reverse(route, args=[self.event.slug]))
                self.assertNotContains(
                    response, reverse("volunteer:unsubscribe", args=[self.event.slug])
                )

    def test_subscribed_volunteer_sees_cancellation_action(self):
        Subscription.objects.create(event=self.event, volunteer=self.volunteer)
        self.client.force_login(self.volunteer_user)

        response = self.client.get(self.event.get_absolute_url())

        self.assertContains(response, reverse("volunteer:unsubscribe", args=[self.event.slug]))
        self.assertNotContains(response, reverse("volunteer:subscribe", args=[self.event.slug]))

    def test_non_organization_cannot_see_create_action_on_empty_my_events(self):
        for user in (self.volunteer_user, self.user_without_profile):
            self.client.force_login(user)
            with self.subTest(user=user.username):
                response = self.client.get(reverse("event:list_my_events"))
                self.assertNotContains(response, reverse("event:create_event"))

    def test_organization_sees_management_actions_on_my_events(self):
        self.client.force_login(self.organization_user)

        response = self.client.get(reverse("event:list_my_events"))

        self.assertContains(response, reverse("event:create_event"))
        self.assertContains(response, reverse("event:edit_event", args=[self.event.slug]))
        self.assertContains(response, reverse("event:delete_event", args=[self.event.slug]))
