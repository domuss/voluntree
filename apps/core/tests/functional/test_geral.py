"""Testes funcionais gerais: inicialização, autenticação e proteção de rotas.

O inventário explicita as combinações rota/método cobertas pelas Sprints 1 e 2.
"""
from django.core.management import call_command
from django.test import Client, TestCase, tag
from django.urls import NoReverseMatch, reverse

from apps.core.tests import ScenarioMixin, case
from apps.organization.models import Event
from apps.social.models import Comment, Post
from apps.user.models import Follow, User
from apps.volunteer.models import Subscription

# Inventário explícito: cada método é um cenário funcional independente.
PRIVATE_ROUTES = [
    ("V01", "core:home", ("GET",), "none"),
    ("V02", "event:list_events", ("GET",), "none"),
    ("V02", "event:event_details", ("GET",), "event"),
    ("V03", "event:list_my_events", ("GET",), "none"),
    ("V03", "event:create_event", ("GET", "POST"), "none"),
    ("V03", "event:edit_event", ("GET", "POST"), "event"),
    ("V03", "event:delete_event", ("GET", "DELETE", "POST"), "event"),
    ("V03", "event:event_volunteers", ("GET",), "event"),
    ("V03", "event:checked_in", ("GET",), "event"),
    ("V03", "event:check_in", ("GET", "POST"), "checkin"),
    ("V04", "volunteer:subscribe", ("POST",), "event"),
    ("V04", "volunteer:unsubscribe", ("POST",), "event"),
    ("V04", "volunteer:mySubscriptions", ("GET",), "none"),
    ("V04", "volunteer:qrcode", ("GET",), "event"),
    ("V04", "volunteer:qrcode_generate", ("POST",), "event"),
    ("V05", "social:feed", ("GET", "POST"), "none"),
    ("V05", "social:my_posts", ("GET", "POST"), "none"),
    ("V05", "social:archived_posts", ("GET", "POST"), "none"),
    ("V05", "social:user_posts", ("GET", "POST"), "user"),
    ("V05", "social:post_detail", ("GET",), "post"),
    ("V05", "social:edit_post", ("GET", "POST", "PUT", "PATCH"), "post"),
    ("V05", "social:archive_post", ("POST",), "post"),
    ("V05", "social:add_comment", ("GET", "POST"), "post"),
    ("V05", "social:delete_comment", ("POST", "DELETE"), "comment"),
    ("V05", "social:like_post", ("POST",), "post"),
    ("V05", "social:post_likes", ("GET",), "post"),
    ("V05", "social:delete_post", ("POST",), "post"),
    ("V05", "user:profile", ("GET",), "user"),
    ("V05", "user:follow", ("POST",), "user"),
    ("V05", "user:logout", ("POST",), "none"),
    ("V06", "admin:index", ("GET",), "none"),
    ("V06", "admin:logout", ("POST",), "none"),
    ("V06", "admin:user_user_changelist", ("GET", "POST"), "none"),
    ("V06", "admin:user_user_add", ("GET", "POST"), "none"),
    ("V06", "admin:user_user_change", ("GET", "POST"), "admin_user"),
    ("V06", "admin:user_user_delete", ("GET", "POST"), "admin_user"),
    ("V06", "admin:user_user_history", ("GET",), "admin_user"),
]


def route_args(owner, kind):
    return {"none": [], "event": [owner.event.slug],
            "checkin": [owner.event.slug, owner.clara.volunteer.pk],
            "post": [owner.post.pk], "comment": [owner.comment.pk],
            "user": [owner.casa.pk], "admin_user": [owner.clara.pk]}[kind]


@tag("functional")
class GeneralHTTPTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.post = Post.objects.create(author=self.casa, title="Publicação pública", content="Conteúdo seguro")
        self.comment = Comment.objects.create(post=self.post, author=self.clara, content="Comentário")

    def assert_private(self, response, admin=False):
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse("admin:login" if admin else "user:login")), response.url)

    @case("TC-S1-US31146-CA31212")
    def test_project_smoke(self):
        call_command("check", verbosity=0)
        self.assertContains(self.client.get(reverse("user:login")), "Fazer login")



def add_test(name, identifier, variation, body):
    body.__name__ = name
    setattr(GeneralHTTPTests, name, case(identifier, variation=variation)(body))


def anonymous_route_factory(route, method, kind):
    def test(self):
        before = (User.objects.count(), Event.objects.count(), Subscription.objects.count(), Post.objects.count(), Follow.objects.count())
        try:
            url = reverse(route, args=route_args(self, kind))
        except NoReverseMatch:
            self.fail(f"Rota privada prevista sem implementação: {route}")
        data = {"_method": "DELETE"} if route == "event:delete_event" and method == "POST" else {}
        response = getattr(self.client, method.lower())(url, data)
        self.assert_private(response, admin=route.startswith("admin:"))
        self.assertEqual((User.objects.count(), Event.objects.count(), Subscription.objects.count(), Post.objects.count(), Follow.objects.count()), before)
        for public in ("user:login", "user:signup_volunteer", "user:signup_organization", "admin:login"):
            self.assertEqual(self.client.get(reverse(public)).status_code, 200)
    return test


for identifier in ("SPEC-S2-US32208-CA32202", "SPEC-S2-US32208-CA32206"):
    for group, route, methods, kind in PRIVATE_ROUTES:
        for method in methods:
            key = route.replace(":", "_") + "_" + method.lower()
            add_test("test_" + identifier.split("-")[-1].lower() + "_" + key, identifier,
                     group + ":" + route + ":" + method,
                     anonymous_route_factory(route, method, kind))


ROLE_ROUTES = [
    ("SPEC-S2-US32209-CA32204", "V01", "volunteer:subscribe", "POST", "event", "casa"),
    ("SPEC-S2-US32209-CA32204", "V02", "volunteer:unsubscribe", "POST", "event", "casa"),
    ("SPEC-S2-US32209-CA32204", "V03", "volunteer:mySubscriptions", "GET", "none", "casa"),
    ("SPEC-S2-US32209-CA32204", "V04", "volunteer:qrcode", "GET", "event", "casa"),
    ("SPEC-S2-US32209-CA32205", "V01", "event:create_event", "GET", "none", "clara"),
    ("SPEC-S2-US32209-CA32205", "V01", "event:create_event", "POST", "none", "clara"),
    ("SPEC-S2-US32209-CA32205", "V02", "event:edit_event", "GET", "event", "clara"),
    ("SPEC-S2-US32209-CA32205", "V02", "event:edit_event", "POST", "event", "clara"),
    ("SPEC-S2-US32209-CA32205", "V03", "event:delete_event", "GET", "event", "clara"),
    ("SPEC-S2-US32209-CA32205", "V03", "event:delete_event", "DELETE", "event", "clara"),
    ("SPEC-S2-US32209-CA32205", "V04", "event:list_my_events", "GET", "none", "clara"),
    ("SPEC-S2-US32209-CA32205", "V05", "event:check_in", "GET", "checkin", "clara"),
    ("SPEC-S2-US32209-CA32205", "V05", "event:check_in", "POST", "checkin", "clara"),
]


def role_route_factory(route, method, kind, actor):
    def test(self):
        subscription = Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        self.event.check_in_activated = True
        self.event.save(update_fields=["check_in_activated"])
        before = (Event.objects.count(), Subscription.objects.count(), subscription.showed_up_at, self.event.title)
        self.client.force_login(getattr(self, actor))
        data = self.event_data(title="Novo evento autorização", check_in_activated=True) if method == "POST" and route in ("event:create_event", "event:edit_event") else {}
        url = reverse(route, args=route_args(self, kind))
        response = getattr(self.client, method.lower())(url, data)
        self.assertEqual(response.status_code, 403)
        subscription.refresh_from_db()
        self.event.refresh_from_db()
        self.assertEqual((Event.objects.count(), Subscription.objects.count(), subscription.showed_up_at, self.event.title), before)
        # O mesmo alvo/dados funciona com o perfil permitido; não basta negar todos.
        self.client.force_login(self.clara if actor == "casa" else self.casa)
        if route == "event:delete_event" and method == "DELETE":
            subscription.delete()  # Exclusão possui regra independente de inscrições.
        authorized = getattr(self.client, method.lower())(url, data)
        self.assertIn(authorized.status_code, (200, 302))
    return test


for identifier, variation, route, method, kind, actor in ROLE_ROUTES:
    add_test("test_role_" + route.replace(":", "_") + "_" + method.lower(), identifier,
             variation + ":" + route + ":" + method, role_route_factory(route, method, kind, actor))


def csrf_factory(operation):
    def test(self):
        client = Client(enforce_csrf_checks=True, raise_request_exception=False)
        actor = self.casa if operation in ("create", "edit", "delete_event") else self.clara
        client.force_login(actor)
        if operation in ("unsubscribe",):
            Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        if operation == "delete_post":
            self.post.author = self.clara
            self.post.save(update_fields=["author"])
        mapping = {
            "create": ("event:create_event", [], self.event_data(title="Evento novo CSRF")),
            "edit": ("event:edit_event", [self.event.slug], self.event_data(title="Evento editado CSRF")),
            "subscribe": ("volunteer:subscribe", [self.event.slug], {}),
            "unsubscribe": ("volunteer:unsubscribe", [self.event.slug], {}),
            "delete_post": ("social:delete_post", [self.post.pk], {}),
            "delete_event": ("event:delete_event", [self.event.slug], {"_method": "DELETE"}),
        }
        route, args, data = mapping[operation]
        url = reverse(route, args=args)
        client.get(reverse("event:list_events"))
        before = (Event.objects.count(), Subscription.objects.count(), Post.objects.count(), self.event.title)
        try:
            missing_token = client.post(url, data)
        except TypeError as error:
            self.fail(f"Esperado 403 por CSRF ausente; aplicação lançou {type(error).__name__}: {error}")
        self.assertEqual(missing_token.status_code, 403)
        self.assertEqual(client.post(url, {**data, "csrfmiddlewaretoken": "invalido"}).status_code, 403)
        self.event.refresh_from_db()
        self.assertEqual((Event.objects.count(), Subscription.objects.count(), Post.objects.count(), self.event.title), before)
        response = client.post(url, {**data, "csrfmiddlewaretoken": client.cookies["csrftoken"].value})
        self.assertEqual(response.status_code, 302)
        if operation == "create":
            self.assertTrue(Event.objects.filter(title="Evento novo CSRF").exists())
        elif operation == "edit":
            self.event.refresh_from_db()
            self.assertEqual(self.event.title, "Evento editado CSRF")
        elif operation == "subscribe":
            self.assertEqual(Subscription.objects.filter(volunteer=self.clara.volunteer, event=self.event).count(), 1)
        elif operation == "unsubscribe":
            self.assertFalse(Subscription.objects.filter(volunteer=self.clara.volunteer, event=self.event).exists())
        elif operation == "delete_post":
            self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())
        else:
            self.assertFalse(Event.objects.filter(pk=self.event.pk).exists())
    return test


for variation, operation in [("V01", "create"), ("V01", "edit"), ("V02", "subscribe"), ("V02", "unsubscribe"), ("V03", "delete_post"), ("V04", "delete_event")]:
    add_test("test_csrf_" + operation, "SPEC-S2-US32208-csrf-mutacoes", variation + ":" + operation,
             csrf_factory(operation))


# Regressões de navegação compartilhada.
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.organization.models import Event, Organization
from apps.user.models import User
from apps.volunteer.models import Subscription, Volunteer


@tag("functional")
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
                    response = self.client.get(reverse(route), follow=True)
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
