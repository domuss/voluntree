from django.test import TestCase
from django.urls import reverse

from apps.organization.models import Organization
from apps.user.models import User
from apps.volunteer.models import Volunteer

from .models import Post


class FeedTests(TestCase):
    def setUp(self):
        self.volunteer = User.objects.create_user(
            email="maria@example.com", username="maria", name="Maria", password="senha-forte-123"
        )
        Volunteer.objects.create(user=self.volunteer, cpf="529.982.247-25")

        self.organization = User.objects.create_user(
            email="casa@example.com", username="casa", name="Casa Amiga", password="senha-forte-123"
        )
        Organization.objects.create(user=self.organization, cnpj="11.222.333/0001-81")

    def test_feed_requires_login(self):
        response = self.client.get(reverse("social:feed"))
        self.assertRedirects(
            response,
            f"{reverse('user:login')}?next={reverse('social:feed')}",
        )

    def test_create_post_sets_logged_user_as_author(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(
            reverse("social:feed"), {"title": "Olá!", "content": "Primeiro post!"}
        )

        self.assertRedirects(response, reverse("social:feed"))
        post = Post.objects.get()
        self.assertEqual(post.author, self.volunteer)
        self.assertEqual(post.title, "Olá!")
        self.assertEqual(post.content, "Primeiro post!")

    def test_blank_post_is_rejected(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(
            reverse("social:feed"), {"title": "Olá!", "content": "   "}
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Post.objects.exists())

    def test_post_without_title_is_rejected(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(
            reverse("social:feed"), {"title": "   ", "content": "Conteúdo"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Post.objects.exists())

    def test_feed_lists_posts_with_author_type(self):
        Post.objects.create(author=self.volunteer, title="Primeiro dia", content="Post da Maria")
        Post.objects.create(author=self.organization, title="Mutirão na praia", content="Post da ONG")
        self.client.force_login(self.volunteer)

        response = self.client.get(reverse("social:feed"))

        self.assertContains(response, "Primeiro dia")
        self.assertContains(response, "Mutirão na praia")
        self.assertContains(response, "Post da Maria")
        self.assertContains(response, "Post da ONG")
        self.assertContains(response, ">ONG</span>", html=False)
        self.assertContains(response, ">Voluntário</span>", html=False)

    def test_author_can_delete_own_post(self):
        post = Post.objects.create(author=self.volunteer, content="Vou apagar")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("social:delete_post", args=[post.pk]))

        self.assertRedirects(response, reverse("social:feed"))
        self.assertFalse(Post.objects.exists())

    def test_user_cannot_delete_someone_elses_post(self):
        post = Post.objects.create(author=self.organization, content="Post da ONG")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("social:delete_post", args=[post.pk]))

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())

    def test_delete_requires_post_method(self):
        post = Post.objects.create(author=self.volunteer, content="Fica")
        self.client.force_login(self.volunteer)

        response = self.client.get(reverse("social:delete_post", args=[post.pk]))

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())
