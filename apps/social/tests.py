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


class SocialInteractionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(email="owner@example.com", username="owner", name="Autora", password="senha-forte-123")
        cls.other = User.objects.create_user(email="other@example.com", username="other", name="Leitora", password="senha-forte-123")
        cls.post = Post.objects.create(author=cls.owner, title="Mutirão", content="Vamos ajudar!")

    def setUp(self):
        self.client.force_login(self.owner)

    def url(self, name, pk=None):
        return reverse(f"social:{name}", args=[self.post.pk if pk is None else pk])

    def test_like_state_and_count_follow_all_acceptance_criteria(self):
        from .models import PostLike
        self.client.force_login(self.other)
        for action, liked, count in [("like", True, 1), ("like", True, 1), ("unlike", False, 0), ("unlike", False, 0)]:
            response = self.client.post(self.url("like_post"), {"action": action}, HTTP_ACCEPT="application/json")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json(), {"liked": liked, "count": count})
            self.assertEqual(PostLike.objects.count(), count)
            feed = self.client.get(reverse("social:feed"))
            self.assertContains(feed, 'aria-pressed="true"' if liked else 'aria-pressed="false"')
        self.assertEqual(self.client.get(self.url("like_post")).status_code, 405)
        self.assertEqual(self.client.post(self.url("like_post"), {"action": "invalid"}).status_code, 400)

    def test_like_uniqueness_is_enforced_by_database(self):
        from django.db import IntegrityError, transaction
        from .models import PostLike
        PostLike.objects.create(post=self.post, user=self.owner)
        with self.assertRaises(IntegrityError), transaction.atomic():
            PostLike.objects.create(post=self.post, user=self.owner)

    def test_anonymous_cannot_mutate(self):
        from .models import Comment, PostLike
        self.client.logout()
        for name, data in [("like_post", {"action": "like"}), ("add_comment", {"content": "Oi"}), ("archive_post", {"action": "archive"}), ("edit_post", {"title": "X", "content": "Y"})]:
            self.assertEqual(self.client.post(self.url(name), data).status_code, 302)
        self.assertFalse(PostLike.objects.exists())
        self.assertFalse(Comment.objects.exists())
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Mutirão")
        self.assertIsNone(self.post.archived_at)

    def test_only_owner_can_edit_archive_restore(self):
        self.client.force_login(self.other)
        for name, data in [("edit_post", {"title": "Mudou", "content": "X"}), ("archive_post", {"action": "archive"}), ("archive_post", {"action": "restore"})]:
            self.assertEqual(self.client.post(self.url(name), data).status_code, 404)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("edit_post")).status_code, 200)
        self.client.post(self.url("edit_post"), {"title": "Atualizado", "content": "Novo texto", "author": self.other.pk})
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Atualizado")
        self.assertEqual(self.post.author, self.owner)
        for content in ["   ", "a" * 1001]:
            self.client.post(self.url("edit_post"), {"title": "Falha", "content": content})
            self.post.refresh_from_db()
            self.assertEqual(self.post.title, "Atualizado")

    def test_archive_is_private_reversible_and_blocks_interactions(self):
        from .models import Comment, PostLike
        comment = Comment.objects.create(post=self.post, author=self.owner, content="Preservar")
        PostLike.objects.create(post=self.post, user=self.other)
        self.client.post(self.url("archive_post"), {"action": "archive"})
        self.assertNotContains(self.client.get(reverse("social:feed")), "Vamos ajudar!")
        self.assertContains(self.client.get(reverse("social:archived_posts")), "Vamos ajudar!")
        self.assertEqual(self.client.get(self.url("post_detail")).status_code, 200)
        for user in [self.owner, self.other]:
            self.client.force_login(user)
            for name, data in [("like_post", {"action": "like"}), ("add_comment", {"content": "Bloqueado"})]:
                self.assertEqual(self.client.post(self.url(name), data).status_code, 404)
        self.assertEqual(self.client.get(self.url("post_detail")).status_code, 404)
        self.assertEqual(self.client.get(self.url("post_likes")).status_code, 404)
        self.assertNotContains(self.client.get(self.url("user_posts", self.owner.pk)), "Vamos ajudar!")
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("archive_post")).status_code, 405)
        self.client.post(self.url("archive_post"), {"action": "restore"})
        self.assertContains(self.client.get(reverse("social:feed")), "Vamos ajudar!")
        self.assertTrue(Comment.objects.filter(pk=comment.pk).exists())
        self.assertEqual(PostLike.objects.count(), 1)

    def test_user_lists_are_filtered_and_paginated(self):
        Post.objects.create(author=self.other, title="Outro autor", content="Outro")
        Post.objects.bulk_create([Post(author=self.owner, title=f"Post {i}", content="Texto") for i in range(21)])
        response = self.client.get(reverse("social:my_posts"))
        self.assertNotContains(response, "Outro autor")
        self.assertEqual(len(response.context["posts"]), 20)
        response = self.client.get(self.url("user_posts", self.owner.pk), {"page": 2})
        self.assertEqual(len(response.context["posts"]), 2)

    def test_create_reply_and_nested_reply_with_authenticated_author(self):
        from .models import Comment
        self.client.post(self.url("add_comment"), {"content": "Primeiro", "author": self.other.pk})
        root = Comment.objects.get()
        self.assertEqual(root.author, self.owner)
        self.client.force_login(self.other)
        self.client.post(self.url("add_comment"), {"content": "Resposta", "parent": root.pk})
        reply = Comment.objects.get(parent=root)
        self.client.post(self.url("add_comment"), {"content": "Outra resposta", "parent": reply.pk})
        response = self.client.get(self.url("post_detail"))
        self.assertContains(response, "Primeiro")
        self.assertContains(response, "Outra resposta")
        self.assertEqual([c.content for c in response.context["comments"]], ["Primeiro", "Resposta", "Outra resposta"])
        self.assertEqual(response.context["post"].comment_count, 3)

    def test_invalid_comments_and_cross_post_replies_are_rejected(self):
        from .models import Comment
        other_post = Post.objects.create(author=self.other, title="Outro", content="Outro")
        foreign = Comment.objects.create(post=other_post, author=self.other, content="Fora")
        for content in ["   ", "a" * 1001]:
            response = self.client.post(self.url("add_comment"), {"content": content})
            self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.post(self.url("add_comment"), {"content": "X", "parent": foreign.pk}).status_code, 404)
        self.assertFalse(self.post.comments.exists())
        self.assertEqual(self.client.get(self.url("add_comment")).status_code, 405)

    def test_comment_deletion_removes_text_preserves_replies_and_checks_author(self):
        from .models import Comment
        root = Comment.objects.create(post=self.post, author=self.owner, content="Remover texto")
        reply = Comment.objects.create(post=self.post, author=self.other, content="Manter resposta", parent=root)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.url("delete_comment", root.pk)).status_code, 404)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("delete_comment", root.pk)).status_code, 405)
        self.client.post(self.url("delete_comment", root.pk))
        root.refresh_from_db()
        self.assertEqual(root.content, "")
        self.assertIsNotNone(root.deleted_at)
        self.assertTrue(Comment.objects.filter(pk=reply.pk).exists())
        response = self.client.get(self.url("post_detail"))
        self.assertContains(response, "Comentário excluído")
        self.assertContains(response, "Manter resposta")
        self.assertEqual(response.context["post"].comment_count, 1)
        self.assertEqual(self.client.post(self.url("add_comment"), {"content": "Nova", "parent": root.pk}).status_code, 404)

    def test_likes_consultation_has_identity_order_pagination_and_empty_state(self):
        from .models import PostLike
        response = self.client.get(self.url("post_likes"))
        self.assertContains(response, "ainda não recebeu curtidas")
        PostLike.objects.create(post=self.post, user=self.owner)
        PostLike.objects.create(post=self.post, user=self.other)
        response = self.client.get(self.url("post_likes"))
        self.assertContains(response, "Autora")
        self.assertContains(response, "Leitora")
        self.assertEqual([like.user for like in response.context["page_obj"]], [self.other, self.owner])
        self.assertEqual(self.client.post(self.url("post_likes")).status_code, 405)

    def test_mutations_require_csrf(self):
        from django.test import Client
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        for name, data in [("like_post", {"action": "like"}), ("add_comment", {"content": "Oi"}), ("archive_post", {"action": "archive"})]:
            self.assertEqual(client.post(self.url(name), data).status_code, 403)

    def test_counts_are_not_multiplied_by_comments_and_likes_and_text_is_escaped(self):
        from .models import Comment, PostLike
        PostLike.objects.create(post=self.post, user=self.owner)
        PostLike.objects.create(post=self.post, user=self.other)
        Comment.objects.create(post=self.post, author=self.owner, content='<script>alert(1)</script>')
        Comment.objects.create(post=self.post, author=self.other, content='Segundo')
        response = self.client.get(self.url('post_detail'))
        self.assertEqual(response.context['post'].like_count, 2)
        self.assertEqual(response.context['post'].comment_count, 2)
        self.assertContains(response, '&lt;script&gt;alert(1)&lt;/script&gt;')
        self.assertNotContains(response, '<script>alert(1)</script>')

    def test_reply_target_must_be_a_valid_identifier(self):
        self.assertEqual(self.client.get(self.url('post_detail'), {'reply_to': 'invalid'}).status_code, 400)
        self.assertEqual(self.client.post(self.url('add_comment'), {'content': 'Texto', 'parent': 'invalid'}).status_code, 400)
