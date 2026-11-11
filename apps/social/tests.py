from zoneinfo import ZoneInfo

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

        self.assertRedirects(response, reverse("social:archived_posts"))
        post.refresh_from_db()
        self.assertIsNotNone(post.archived_at)

    def test_user_cannot_delete_someone_elses_post(self):
        post = Post.objects.create(author=self.organization, content="Post da ONG")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("social:delete_post", args=[post.pk]))

        self.assertEqual(response.status_code, 403)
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
            self.assertEqual(self.client.post(self.url(name), data).status_code, 403)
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
        self.assertEqual(self.client.get(self.url("add_comment")).status_code, 200)

    def test_comment_deletion_removes_text_preserves_replies_and_checks_author(self):
        from .models import Comment
        root = Comment.objects.create(post=self.post, author=self.owner, content="Remover texto")
        reply = Comment.objects.create(post=self.post, author=self.other, content="Manter resposta", parent=root)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.url("delete_comment", root.pk)).status_code, 403)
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

    def test_put_replaces_fields_and_patch_preserves_omitted_fields(self):
        response = self.client.put(self.url("edit_post"), {
            "title": "Título novo", "content": "Conteúdo novo", "author": self.other.pk,
        }, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["content"], "Conteúdo novo")
        response = self.client.patch(self.url("edit_post"), {"title": "Só o título"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Só o título")
        self.assertEqual(self.post.content, "Conteúdo novo")
        self.assertEqual(self.post.author, self.owner)
        self.assertContains(self.client.get(self.url("post_detail")), "Só o título")
        self.assertContains(self.client.get(reverse("social:feed")), "Conteúdo novo")

    def test_edit_validates_required_fields_lengths_and_malformed_bodies(self):
        for method, data in [
            ("put", {"title": "Falta texto"}),
            ("put", {"content": "Falta título"}),
            ("patch", {"content": "  "}),
            ("patch", {"title": "  "}),
            ("patch", {"title": "a" * 151}),
            ("patch", {"content": "a" * 1001}),
        ]:
            with self.subTest(method=method, data=data):
                response = getattr(self.client, method)(self.url("edit_post"), data, content_type="application/json")
                self.assertEqual(response.status_code, 400)
                self.assertIn("errors", response.json())
        for body in ['{"title":', '[]', 'null']:
            self.assertEqual(self.client.patch(self.url("edit_post"), body, content_type="application/json").status_code, 400)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Mutirão")
        self.assertEqual(self.post.content, "Vamos ajudar!")

    def test_edit_permission_errors_are_explicit_for_every_method(self):
        self.client.force_login(self.other)
        for method in ("get", "put", "patch", "post"):
            response = getattr(self.client, method)(self.url("edit_post"), HTTP_ACCEPT="application/json")
            self.assertEqual(response.status_code, 403)
            self.assertIn("permissão", response.json()["error"])
        self.assertContains(self.client.get(self.url("edit_post")), "permissão", status_code=403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.content, "Vamos ajudar!")

    def test_edit_accepts_urlencoded_patch_and_existing_form_method_override(self):
        response = self.client.patch(self.url("edit_post"), "content=Texto+alterado", content_type="application/x-www-form-urlencoded")
        self.assertEqual(response.status_code, 200)
        response = self.client.post(self.url("edit_post"), {"_method": "PATCH", "title": "Via formulário"})
        self.assertEqual(response.status_code, 200)
        self.post.refresh_from_db()
        self.assertEqual(self.post.content, "Texto alterado")
        self.assertEqual(self.post.title, "Via formulário")

    def test_user_profile_shows_only_active_posts_in_reverse_chronological_order(self):
        from django.utils import timezone
        older = Post.objects.create(author=self.owner, title="Mais antigo", content="Primeiro")
        Post.objects.filter(pk=older.pk).update(created_at=self.post.created_at - timezone.timedelta(days=1))
        Post.objects.create(author=self.other, title="Não pertence", content="Fora")
        Post.objects.create(author=self.owner, title="Arquivo privado", content="Fora", archived_at=timezone.now())
        self.client.force_login(self.other)
        response = self.client.get(self.url("user_posts", self.owner.pk))
        self.assertEqual([p.pk for p in response.context["posts"]], [self.post.pk, older.pk])
        self.assertEqual(response.context["profile_user"], self.owner)
        self.assertContains(response, 'aria-label="Perfil do usuário"')
        self.assertContains(response, "Carregando publicações")
        self.assertNotContains(response, "Não pertence")
        self.assertNotContains(response, "Arquivo privado")
        Post.objects.filter(author=self.other).delete()
        self.assertContains(self.client.get(self.url("user_posts", self.other.pk)), "Nenhum post ainda")
        self.other.is_active = False
        self.other.save()
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("user_posts", self.other.pk)).status_code, 404)

    def test_archive_json_preserves_data_and_requires_author(self):
        from .models import Comment, PostLike
        comment = Comment.objects.create(post=self.post, author=self.other, content="Preservado")
        PostLike.objects.create(post=self.post, user=self.other)
        self.assertContains(self.client.get(reverse("social:feed")), 'data-archive-post')
        self.assertContains(self.client.get(reverse("social:feed")), 'id="social-confirm-dialog"')
        response = self.client.post(self.url("archive_post"), {"action": "archive"}, HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["archived"])
        self.post.refresh_from_db()
        self.assertIsNotNone(self.post.archived_at)
        self.assertEqual(self.post.content, "Vamos ajudar!")
        self.assertTrue(Comment.objects.filter(pk=comment.pk).exists())
        self.assertEqual(self.post.likes.count(), 1)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.url("archive_post"), {"action": "archive"}, HTTP_ACCEPT="application/json").status_code, 403)
        self.assertEqual(self.client.get(self.url("add_comment")).status_code, 404)

    def test_comment_endpoint_is_post_scoped_chronological_and_paginated(self):
        from .models import Comment
        records = [Comment.objects.create(post=self.post, author=self.owner, content=f"Mensagem {i}") for i in range(22)]
        other_post = Post.objects.create(author=self.other, title="Outro", content="Outro")
        Comment.objects.create(post=other_post, author=self.other, content="Comentário de fora")
        deleted = Comment.objects.create(post=self.post, author=self.other, content="Excluído")
        self.client.delete(self.url("delete_comment", deleted.pk), HTTP_ACCEPT="application/json")
        response = self.client.get(self.url("add_comment"), HTTP_ACCEPT="application/json")
        data = response.json()
        self.assertEqual(data["count"], 22)
        self.assertEqual(data["num_pages"], 2)
        self.assertEqual([c["id"] for c in data["results"]], [c.pk for c in records[:20]])
        self.assertTrue(all(c["post_id"] == self.post.pk for c in data["results"]))
        self.assertNotIn("Comentário de fora", data["html"])
        response = self.client.get(self.url("add_comment"), {"page": 2}, HTTP_ACCEPT="application/json")
        self.assertEqual([c["id"] for c in response.json()["results"]], [c.pk for c in records[20:]])
        self.assertContains(self.client.get(self.url("post_detail")), 'data-toggle-comments')
        self.assertContains(self.client.get(self.url("post_detail")), 'data-comment-page="2"')

    def test_comment_pages_keep_ancestor_context_without_counting_it_twice(self):
        from .models import Comment
        root = Comment.objects.create(post=self.post, author=self.owner, content="Comentário principal")
        for i in range(19):
            Comment.objects.create(post=self.post, author=self.other, content=f"Outra conversa {i}")
        reply = Comment.objects.create(post=self.post, author=self.other, parent=root, content="Resposta em outra página")
        response = self.client.get(self.url("add_comment"), {"page": 2}, HTTP_ACCEPT="application/json")
        data = response.json()
        self.assertEqual(data["count"], 21)
        self.assertEqual([c["id"] for c in data["results"]], [reply.pk])
        self.assertIn("Contexto da resposta", data["html"])
        self.assertIn("Comentário principal", data["html"])
        self.assertIn("margin-left: 16px", data["html"])

    def test_json_parent_id_replies_update_count_and_reject_invalid_parents(self):
        from .models import Comment
        root = Comment.objects.create(post=self.post, author=self.owner, content="Principal")
        self.client.force_login(self.other)
        response = self.client.post(self.url("add_comment"), {"content": "Resposta", "parent_id": root.pk}, content_type="application/json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["count"], 2)
        reply = Comment.objects.get(pk=response.json()["id"])
        self.assertEqual(reply.parent, root)
        self.assertEqual(reply.author, self.other)
        for content in ("", " ", "a" * 1001):
            response = self.client.post(self.url("add_comment"), {"content": content, "parent_id": root.pk}, content_type="application/json")
            self.assertEqual(response.status_code, 400)
            self.assertIn("content", response.json()["errors"])
        other_post = Post.objects.create(author=self.owner, title="Outro", content="Outro")
        foreign = Comment.objects.create(post=other_post, author=self.owner, content="Fora")
        self.assertEqual(self.client.post(self.url("add_comment"), {"content": "Falha", "parent_id": foreign.pk}, content_type="application/json").status_code, 404)
        self.assertEqual(self.post.comments.count(), 2)

    def test_delete_comment_allows_post_owner_and_comment_author_but_hides_button_for_others(self):
        from .models import Comment
        third = User.objects.create_user(email="third@example.com", username="third", name="Terceira")
        comment = Comment.objects.create(post=self.post, author=self.other, content="Remover")
        reply = Comment.objects.create(post=self.post, author=third, content="Preservar", parent=comment)
        self.client.force_login(third)
        response = self.client.get(self.url("post_detail"))
        self.assertNotContains(response, self.url("delete_comment", comment.pk))
        self.assertEqual(self.client.delete(self.url("delete_comment", comment.pk), HTTP_ACCEPT="application/json").status_code, 403)
        for user in (self.other, self.owner):
            self.client.force_login(user)
            self.assertContains(self.client.get(self.url("post_detail")), self.url("delete_comment", comment.pk))
        response = self.client.delete(self.url("delete_comment", comment.pk), HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["count"], 1)
        comment.refresh_from_db()
        self.assertEqual(comment.content, "")
        self.assertIsNotNone(comment.deleted_at)
        self.assertTrue(Comment.objects.filter(pk=reply.pk).exists())
        # A retry cannot decrement the total a second time.
        self.assertEqual(self.client.delete(self.url("delete_comment", comment.pk)).json()["count"], 1)
        self.client.force_login(third)
        self.assertEqual(self.client.delete(self.url("delete_comment", reply.pk)).json()["count"], 0)
        self.assertContains(self.client.get(self.url("post_detail")), "Ainda não há comentários")

    def test_likes_json_exposes_paginated_profile_summaries_only_for_selected_post(self):
        from .models import PostLike
        response = self.client.get(self.url("post_likes"), HTTP_ACCEPT="application/json")
        self.assertEqual(response.json()["results"], [])
        self.assertIn("ainda não recebeu curtidas", response.json()["html"])
        for i in range(22):
            user = User.objects.create_user(email=f"liker{i}@example.com", username=f"liker{i}", name=f"Pessoa {i}", photo_url=f"https://example.com/avatar{i}.png")
            PostLike.objects.create(post=self.post, user=user)
        self.client.force_login(self.other)
        response = self.client.get(self.url("post_likes"), HTTP_ACCEPT="text/html, application/json")
        data = response.json()
        self.assertEqual(data["count"], 22)
        self.assertEqual(len(data["results"]), 20)
        self.assertEqual(data["results"][0]["name"], "Pessoa 21")
        self.assertEqual(data["results"][0]["photo_url"], "https://example.com/avatar21.png")
        self.assertNotIn("email", data["results"][0])
        self.assertEqual(len(self.client.get(self.url("post_likes"), {"page": 2}, HTTP_ACCEPT="application/json").json()["results"]), 2)
        other_post = Post.objects.create(author=self.other, title="Outro", content="Outro")
        self.assertEqual(self.client.get(self.url("post_likes", other_post.pk), HTTP_ACCEPT="application/json").json()["count"], 0)

    def test_new_http_methods_require_authentication_and_csrf(self):
        from django.test import Client
        from .models import Comment
        comment = Comment.objects.create(post=self.post, author=self.owner, content="Mensagem")
        self.client.logout()
        for method, url in [("patch", self.url("edit_post")), ("put", self.url("edit_post")), ("delete", self.url("delete_comment", comment.pk))]:
            self.assertEqual(getattr(self.client, method)(url).status_code, 302)
        for url in (self.url("add_comment"), self.url("post_likes"), self.url("user_posts", self.owner.pk)):
            self.assertEqual(self.client.get(url).status_code, 302)
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        self.assertEqual(client.patch(self.url("edit_post"), {"title": "Falha"}, content_type="application/json").status_code, 403)
        self.assertEqual(client.delete(self.url("delete_comment", comment.pk)).status_code, 403)
        client.get(self.url("post_detail"))
        token = client.cookies["csrftoken"].value
        self.assertEqual(client.patch(self.url("edit_post"), {"title": "Com CSRF"}, content_type="application/json", HTTP_X_CSRFTOKEN=token).status_code, 200)
        self.assertEqual(client.delete(self.url("delete_comment", comment.pk), HTTP_X_CSRFTOKEN=token).status_code, 200)

    def test_feed_loads_shared_interactions_and_owner_actions_remain_private(self):
        response = self.client.get(reverse("social:feed"))
        self.assertContains(response, reverse("user:profile", args=[self.owner.pk]))
        self.assertContains(self.client.get(reverse("user:profile", args=[self.owner.pk])), self.url("user_posts", self.owner.pk))
        self.assertContains(response, 'src="/static/social/interactions.js"')
        self.assertContains(response, 'data-edit-post')
        self.assertContains(response, 'id="post-likes-dialog"')
        self.client.force_login(self.other)
        response = self.client.get(reverse("social:feed"))
        self.assertNotContains(response, 'data-edit-post')
        self.assertNotContains(response, 'data-archive-post')
        self.assertContains(response, 'data-post-likes')


class SprintThreeSocialTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        from django.utils import timezone
        from datetime import timedelta
        cls.owner = User.objects.create_user(username='s3owner', email='s3owner@example.com', name='Autora')
        cls.other = User.objects.create_user(username='s3other', email='s3other@example.com', name='Leitora')
        cls.first = Post.objects.create(author=cls.owner, title='Praia', content='Cuidar da natureza')
        cls.second = Post.objects.create(author=cls.other, title='Mutirão', content='Encontro na praia')
        cls.hidden = Post.objects.create(author=cls.other, title='Praia privada', content='Oculto', archived_at=timezone.now())
        cls.old_date = timezone.now() - timedelta(days=3)
        Post.objects.filter(pk=cls.first.pk).update(created_at=cls.old_date)

    def setUp(self):
        self.client.force_login(self.owner)

    def feed(self, **params):
        return self.client.get(reverse('social:feed'), params)

    def test_search_matches_title_and_text_excludes_archived_and_cleans(self):
        response = self.feed(q='praia')
        self.assertEqual([p.pk for p in response.context['posts']], [self.second.pk, self.first.pk])
        self.assertNotContains(response, 'Praia privada')
        self.assertContains(response, 'Limpar filtros')
        self.assertContains(self.feed(q='inexistente'), 'Nenhuma publicação encontrada')
        self.assertEqual(self.feed().context['page_obj'].paginator.count, 2)

    def test_sort_is_deterministic_and_relevance_prioritizes_title(self):
        self.assertEqual([p.pk for p in self.feed(order='oldest').context['posts']], [self.first.pk, self.second.pk])
        self.assertEqual([p.pk for p in self.feed(q='praia', order='relevance').context['posts']], [self.first.pk, self.second.pk])

    def test_inclusive_date_range_and_invalid_filters(self):
        date = self.old_date.astimezone(ZoneInfo('America/Fortaleza')).date().isoformat()
        self.assertEqual([p.pk for p in self.feed(date_from=date, date_to=date).context['posts']], [self.first.pk])
        for params in [{'date_from':'invalid'}, {'date_from':'2026-12-01','date_to':'2026-01-01'}, {'order':'DROP'}, {'q':'x'*151}]:
            response = self.feed(**params)
            self.assertTrue(response.context['filter_form'].errors)
            self.assertEqual(response.context['page_obj'].paginator.count, 0)

    def test_pagination_preserves_search_dates_and_order(self):
        from django.utils import timezone
        Post.objects.bulk_create([Post(author=self.owner, title=f'Praia {i}', content='Texto') for i in range(22)])
        response = self.feed(q='Praia', order='oldest', date_to=timezone.localdate().isoformat())
        self.assertContains(response, 'q=Praia&amp;order=oldest')
        second = self.feed(q='Praia', order='oldest', page=2)
        self.assertEqual(len(second.context['posts']), 4)
        mine = self.client.get(reverse('social:my_posts'), {'q':'praia'})
        self.assertNotIn(self.second.pk, [p.pk for p in mine.context['posts']])

    def test_soft_delete_and_reset_preserve_every_relationship_and_first_timestamp(self):
        from .models import Comment, PostLike
        comment = Comment.objects.create(post=self.first, author=self.other, content='Preservar')
        PostLike.objects.create(post=self.first, user=self.other)
        before = Post.objects.get(pk=self.first.pk)
        endpoint = reverse('social:delete_post', args=[self.first.pk])
        response = self.client.post(endpoint, HTTP_ACCEPT='application/json')
        self.assertTrue(response.json()['archived'])
        self.first.refresh_from_db()
        timestamp = self.first.archived_at
        self.client.post(endpoint)
        self.first.refresh_from_db()
        self.assertEqual(self.first.archived_at, timestamp)
        self.assertEqual(self.client.get(endpoint).status_code, 405)
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse('social:post_detail', args=[self.first.pk])).status_code, 404)
        self.assertEqual(self.client.post(endpoint).status_code, 403)
        self.assertEqual(self.client.post(reverse('social:archive_post', args=[self.first.pk]), {'action':'restore'}).status_code, 403)
        self.client.force_login(self.owner)
        self.client.post(reverse('social:archive_post', args=[self.first.pk]), {'action':'restore'})
        self.first.refresh_from_db()
        self.assertIsNone(self.first.archived_at)
        self.assertEqual((self.first.title,self.first.content,self.first.created_at), (before.title,before.content,before.created_at))
        self.assertTrue(Comment.objects.filter(pk=comment.pk).exists())
        self.assertEqual(self.first.likes.count(), 1)

    def test_nested_comments_paginate_with_parent_context_and_isolate_posts(self):
        from .models import Comment
        parent = Comment.objects.create(post=self.first, author=self.owner, content='Pai')
        Comment.objects.bulk_create([Comment(post=self.first, author=self.owner, content=f'Raiz {i}') for i in range(19)])
        reply = Comment.objects.create(post=self.first, author=self.other, content='Resposta', parent=parent)
        child = Comment.objects.create(post=self.first, author=self.owner, content='Neta', parent=reply)
        Comment.objects.create(post=self.second, author=self.other, content='Outro post')
        endpoint = reverse('social:add_comment', args=[self.first.pk])
        response = self.client.get(endpoint, {'page':2}, HTTP_ACCEPT='application/json')
        self.assertEqual(response.json()['count'], 22)
        self.assertEqual([c['id'] for c in response.json()['results']], [reply.pk, child.pk])
        self.assertContains(response, 'Pai')
        self.assertNotContains(response, 'Outro post')
        self.assertIn('margin-left: 32px', response.json()['html'])
        self.client.post(reverse('social:delete_comment', args=[parent.pk]))
        response = self.client.get(endpoint, {'page':2}, HTTP_ACCEPT='application/json')
        self.assertIn('Comentário excluído',response.json()['html'])
        self.assertEqual(response.json()['count'],21)
