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
        response = self.client.get(reverse("feed"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('feed')}")

    def test_create_post_sets_logged_user_as_author(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(reverse("feed"), {"content": "Primeiro post!"})

        self.assertRedirects(response, reverse("feed"))
        post = Post.objects.get()
        self.assertEqual(post.author, self.volunteer)
        self.assertEqual(post.content, "Primeiro post!")

    def test_blank_post_is_rejected(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(reverse("feed"), {"content": "   "})

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Post.objects.exists())

    def test_feed_lists_posts_with_author_type(self):
        Post.objects.create(author=self.volunteer, content="Post da Maria")
        Post.objects.create(author=self.organization, content="Post da ONG")
        self.client.force_login(self.volunteer)

        response = self.client.get(reverse("feed"))

        self.assertContains(response, "Post da Maria")
        self.assertContains(response, "Post da ONG")
        self.assertContains(response, ">ONG</span>", html=False)
        self.assertContains(response, ">Voluntário</span>", html=False)

    def test_author_can_delete_own_post(self):
        post = Post.objects.create(author=self.volunteer, content="Vou apagar")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("delete_post", args=[post.pk]))

        self.assertRedirects(response, reverse("feed"))
        self.assertFalse(Post.objects.exists())

    def test_user_cannot_delete_someone_elses_post(self):
        post = Post.objects.create(author=self.organization, content="Post da ONG")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("delete_post", args=[post.pk]))

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())

    def test_like_toggles_and_returns_json(self):
        post = Post.objects.create(author=self.organization, content="Curta!")
        self.client.force_login(self.volunteer)
        url = reverse("toggle_like", args=[post.pk])

        response = self.client.post(url, headers={"X-Requested-With": "fetch"})
        self.assertEqual(response.json(), {"liked": True, "like_count": 1})

        response = self.client.post(url, headers={"X-Requested-With": "fetch"})
        self.assertEqual(response.json(), {"liked": False, "like_count": 0})

    def test_like_without_js_redirects_to_feed(self):
        post = Post.objects.create(author=self.organization, content="Curta!")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("toggle_like", args=[post.pk]))

        self.assertRedirects(response, reverse("feed"))
        self.assertTrue(post.likes.filter(pk=self.volunteer.pk).exists())

    def test_feed_shows_like_count_and_likes_received(self):
        post = Post.objects.create(author=self.volunteer, content="Post curtido")
        post.likes.add(self.volunteer, self.organization)
        self.client.force_login(self.volunteer)

        response = self.client.get(reverse("feed"))

        self.assertEqual(response.context["posts"][0].like_count, 2)
        self.assertTrue(response.context["posts"][0].liked)
        self.assertEqual(response.context["likes_received"], 2)

    def test_delete_requires_post_method(self):
        post = Post.objects.create(author=self.volunteer, content="Fica")
        self.client.force_login(self.volunteer)

        response = self.client.get(reverse("delete_post", args=[post.pk]))

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())
