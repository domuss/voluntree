from django.contrib.auth import authenticate
from django.contrib.auth.models import Permission
from django.contrib.messages import get_messages
from django.test import Client, TestCase
from django.urls import reverse

from apps.organization.models import Organization
from apps.volunteer.models import Volunteer
from .models import User


class UserAdminTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = User.objects.create_superuser(
            username="admin", email="admin@example.com", name="Admin", password="Admin-test-739!"
        )
        cls.user = User.objects.create_user(
            username="clara", email="clara@example.com", name="Clara", password="User-test-739!"
        )
        Volunteer.objects.create(user=cls.user, cpf="52998224725")
        cls.organization = User.objects.create_user(
            username="ong", email="ong@example.com", name="Organização", is_active=False
        )
        Organization.objects.create(user=cls.organization, cnpj="11222333000181")

    def setUp(self):
        self.client.force_login(self.admin)
        self.url = reverse("admin:user_user_changelist")
        self.change_url = reverse("admin:user_user_change", args=[self.user.pk])

    def action(self, action, **extra):
        return self.client.post(self.url, {
            "action": action, "_selected_action": [self.user.pk], **extra,
        })

    def test_list_search_and_filters(self):
        response = self.client.get(self.url)
        self.assertContains(response, "Clara")
        self.assertContains(response, "clara@example.com")
        self.assertContains(response, "Voluntário")
        self.assertEqual(tuple(response.context["cl"].list_display[1:]),
                         ("name", "email", "profile_type", "is_active"))
        for query in ({"q": "Clara"}, {"q": "clara@example.com"},
                      {"profile_type": "volunteer"},
                      {"profile_type": "volunteer", "is_active__exact": "1"}):
            with self.subTest(query=query):
                response = self.client.get(self.url, query)
                self.assertEqual(list(response.context["cl"].result_list), [self.user])
        response = self.client.get(self.url, {"profile_type": "organization", "is_active__exact": "0"})
        self.assertEqual(list(response.context["cl"].result_list), [self.organization])
        response = self.client.get(self.url, {"profile_type": "none"})
        self.assertEqual(list(response.context["cl"].result_list), [self.admin])

    def test_password_is_not_exposed(self):
        response = self.client.get(self.change_url)
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "User-test-739!")
        self.assertNotContains(response, self.user.password)

    def test_edit_profile_and_ignore_type_and_status_tampering(self):
        response = self.client.post(self.change_url, {
            "username": "clara", "name": "Clara Atualizada", "email": "CLARA@example.com",
            "photo_url": "https://example.com/photo.png", "profile_type": "organization",
            "is_active": "", "_save": "Salvar",
        })
        self.assertEqual(response.status_code, 302)
        self.user.refresh_from_db()
        self.assertEqual(self.user.name, "Clara Atualizada")
        self.assertEqual(self.user.email, "clara@example.com")
        self.assertTrue(self.user.is_active)
        self.assertTrue(Volunteer.objects.filter(user=self.user).exists())
        self.assertFalse(Organization.objects.filter(user=self.user).exists())
        self.assertTrue(list(get_messages(response.wsgi_request)))

    def test_duplicate_email_rejected_on_edit(self):
        response = self.client.post(self.change_url, {
            "username": "clara", "name": "Clara", "email": "ONG@EXAMPLE.COM",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Este e-mail já está em uso.")
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "clara@example.com")

    def test_create_profiles_and_hash_password(self):
        for kind, document in [("volunteer", {"cpf": "11144477735"}),
                               ("organization", {"cnpj": "11444777000161"}), ("", {})]:
            with self.subTest(kind=kind):
                username = kind or "no_profile"
                response = self.client.post(reverse("admin:user_user_add"), {
                    "username": username, "name": "Novo Usuário",
                    "email": f"{username}@example.com", "profile_type": kind,
                    "password1": "New-user-test-739!", "password2": "New-user-test-739!",
                    **document, "_save": "Salvar",
                })
                self.assertEqual(response.status_code, 302,
                                 response.context and response.context["adminform"].form.errors)
                user = User.objects.get(username=username)
                self.assertTrue(user.check_password("New-user-test-739!"))
                if kind:
                    self.assertTrue(hasattr(user, kind))

    def test_creation_requires_document_and_rejects_duplicate_email(self):
        response = self.client.post(reverse("admin:user_user_add"), {
            "username": "new", "name": "Novo", "email": "CLARA@example.com",
            "profile_type": "volunteer", "password1": "New-user-test-739!",
            "password2": "New-user-test-739!",
        })
        self.assertEqual(response.status_code, 200)
        errors = response.context["adminform"].form.errors
        self.assertIn("email", errors)
        self.assertIn("cpf", errors)
        self.assertFalse(User.objects.filter(username="new").exists())

    def test_physical_deletion_blocked(self):
        response = self.client.get(self.url)
        self.assertNotContains(response, 'value="delete_selected"')
        response = self.client.post(reverse("admin:user_user_delete", args=[self.user.pk]), {"post": "yes"})
        self.assertEqual(response.status_code, 403)
        self.action("delete_selected", post="yes")
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())

    def test_deactivate_requires_confirmation_and_reactivate_restores_login(self):
        self.assertIsNotNone(authenticate(email=self.user.email, password="User-test-739!"))
        response = self.action("deactivate_users")
        self.assertContains(response, "Confirmar desativação")
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)
        self.action("deactivate_users", confirm="yes")
        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertIsNone(authenticate(email=self.user.email, password="User-test-739!"))
        self.assertTrue(Volunteer.objects.filter(user=self.user).exists())
        self.action("reactivate_users")
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)
        self.assertIsNotNone(authenticate(email=self.user.email, password="User-test-739!"))

    def test_view_only_staff_cannot_deactivate(self):
        self.user.is_staff = True
        self.user.save()
        self.user.user_permissions.add(Permission.objects.get(codename="view_user"))
        self.client.force_login(self.user)
        response = self.client.get(self.url)
        self.assertNotContains(response, 'value="deactivate_users"')
        self.action("deactivate_users", confirm="yes")
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)

    def test_deactivation_invalidates_existing_admin_access(self):
        self.user.is_staff = True
        self.user.save()
        user_client = Client()
        user_client.force_login(self.user)
        self.assertEqual(user_client.get(reverse("admin:index")).status_code, 200)
        self.action("deactivate_users", confirm="yes")
        response = user_client.get(reverse("admin:index"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("admin:login"), response.url)

    def test_confirmation_preserves_select_across_and_filters(self):
        url = self.url + "?profile_type=volunteer"
        payload = {"action": "deactivate_users", "_selected_action": [self.user.pk],
                   "select_across": "1"}
        response = self.client.post(url, payload)
        self.assertContains(response, 'name="select_across" value="1"')
        self.client.post(url, {**payload, "confirm": "yes"})
        self.user.refresh_from_db()
        self.admin.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertTrue(self.admin.is_active)
