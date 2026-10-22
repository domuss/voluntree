"""Um teste funcional por feature de posts, comentários e curtidas.

Cada método segue os passos do usuário pelas páginas e confere o que ele vê e o
que ficou gravado, conforme os CAs da feature no OpenProject. As páginas usadas
são as alternativas sem JavaScript; as regras isoladas de modelos, formulários
e views ficam nos testes unitários do app.
"""
import re
from datetime import timedelta

from django.test import TestCase, tag
from django.urls import reverse
from django.utils import timezone

from apps.core.tests import T0, ScenarioMixin
from apps.social.models import Comment, Post, PostLike
from apps.user.models import User


@tag("functional")
class FeatureSocialTests(ScenarioMixin, TestCase):
    @property
    def feed_url(self):
        return reverse("social:feed")

    def make_post(self, author, title, minutes_ago=0, content=None, **values):
        post = Post.objects.create(author=author, title=title, content=content or f"Texto de {title}")
        Post.objects.filter(pk=post.pk).update(created_at=T0 - timedelta(minutes=minutes_ago), **values)
        post.refresh_from_db()
        return post

    def detail_url(self, post):
        return reverse("social:post_detail", args=[post.pk])

    def like_form(self, response, post):
        like_url = reverse("social:like_post", args=[post.pk])
        form = re.search(rf'<form method="post" action="{like_url}" data-like-form>.*?</form>',
                         response.content.decode(), re.S).group()
        return form, re.search(r'name="action" value="(\w+)"', form).group(1)

    def test_feature_30951_cadastro_de_post(self):
        """Feature #30951 — Cadastro de post pelo feed (CAs #32123–#32126)."""
        self.client.force_login(self.clara)
        feed = self.client.get(self.feed_url)
        self.assertContains(feed, f'action="{self.feed_url}"')
        self.assertContains(feed, 'name="title"')
        self.assertContains(feed, 'name="content"')

        empty = self.client.post(self.feed_url, {"title": "Ação solidária", "content": "   "})
        self.assertIn("content", empty.context["form"].errors)
        self.assertFalse(Post.objects.exists())
        response = self.client.post(self.feed_url, {"title": "Ação solidária", "content": "Encontro na praça"}, follow=True)

        self.assertEqual(response.request["PATH_INFO"], self.feed_url)
        post = Post.objects.get()
        self.assertEqual((post.author, post.created_at), (self.clara, T0))
        card = re.search(rf'<article id="post-{post.pk}".*?</article>', response.content.decode(), re.S).group()
        for value in ("Ação solidária", "Encontro na praça", self.clara.name):
            self.assertIn(value, card)

    def test_feature_30970_consulta_de_post_no_feed(self):
        """Feature #30970 — Consulta de post no feed (CAs #32131–#32133)."""
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(self.feed_url), "Nenhum post ainda")
        old = self.make_post(self.casa, "Doação de roupas", minutes_ago=60)
        new = self.make_post(self.joao, "Mutirão de limpeza", minutes_ago=5)

        response = self.client.get(self.feed_url)

        self.assertEqual(list(response.context["posts"]), [new, old])
        for post in (old, new):
            self.assertContains(response, post.title)
            self.assertContains(response, post.content)
            self.assertContains(response, post.author.name)
            self.assertContains(response, timezone.localtime(post.created_at).strftime("%d/%m/%Y %H:%M"))

    def test_feature_30971_consulta_de_post_por_usuario(self):
        """Feature #30971 — Consulta de posts de um usuário (CAs #34233–#34236)."""
        for number in range(1, 22):
            self.make_post(self.casa, f"Post {number:02}", minutes_ago=30 - number)
        self.make_post(self.joao, "Post do João")
        self.make_post(self.casa, "Post arquivado", archived_at=T0)
        self.client.force_login(self.clara)
        posts_url = reverse("social:user_posts", args=[self.casa.pk])
        self.assertContains(self.client.get(reverse("user:profile", args=[self.casa.pk])), f'href="{posts_url}"')

        first = self.client.get(posts_url)
        second = self.client.get(posts_url, {"page": 2})

        self.assertEqual([post.title for post in first.context["posts"]], [f"Post {n:02}" for n in range(21, 1, -1)])
        self.assertEqual([post.title for post in second.context["posts"]], ["Post 01"])
        self.assertNotContains(first, "Post do João")
        self.assertNotContains(first, "Post arquivado")
        self.assertContains(self.client.get(reverse("social:user_posts", args=[self.vizinha.pk])), "Nenhum post ainda")

    def test_feature_30954_alteracao_de_post(self):
        """Feature #30954 — Alteração de post somente pelo autor (CAs #34243–#34246)."""
        post = self.make_post(self.casa, "Campanha do agasalho", content="Doe roupas")
        edit_url = reverse("social:edit_post", args=[post.pk])
        self.client.force_login(self.clara)
        self.assertNotContains(self.client.get(self.detail_url(post)), f'href="{edit_url}"')
        forbidden = self.client.post(edit_url, {"title": "Alterado", "content": "Alterado"})
        self.assertContains(forbidden, "Você não tem permissão para editar esta publicação.", status_code=403)

        self.client.force_login(self.casa)
        self.assertContains(self.client.get(self.detail_url(post)), f'href="{edit_url}"')
        self.assertEqual(self.client.get(edit_url).context["form"]["title"].value(), "Campanha do agasalho")
        invalid = self.client.post(edit_url, {"title": "  ", "content": "Doe roupas e cobertores"})
        self.assertEqual(invalid.status_code, 400)
        self.assertIn("title", invalid.context["form"].errors)
        response = self.client.post(edit_url, {"title": "Campanha do agasalho", "content": "Doe roupas e cobertores"}, follow=True)

        self.assertEqual(response.request["PATH_INFO"], self.detail_url(post))
        self.assertContains(response, "Publicação atualizada.")
        self.assertContains(response, "Doe roupas e cobertores")
        post.refresh_from_db()
        self.assertEqual((post.author, post.content), (self.casa, "Doe roupas e cobertores"))

    def test_feature_30962_arquivacao_de_post(self):
        """Feature #30962 — Arquivação de post pelo autor, com confirmação e exclusão lógica (CAs #34251–#34254)."""
        post = self.make_post(self.casa, "Bazar beneficente")
        PostLike.objects.create(post=post, user=self.joao)
        archive_url = reverse("social:archive_post", args=[post.pk])
        self.client.force_login(self.clara)
        self.assertEqual(self.client.post(archive_url, {"action": "archive"}).status_code, 403)

        self.client.force_login(self.casa)
        feed = self.client.get(self.feed_url).content.decode()
        self.assertIn(f'action="{archive_url}"', feed)
        self.assertIn("Confirmar arquivamento desta publicação?", feed)
        response = self.client.post(archive_url, {"action": "archive"}, follow=True)

        self.assertEqual(response.request["PATH_INFO"], reverse("social:archived_posts"))
        self.assertContains(response, "Publicação arquivada.")
        self.assertContains(response, "Bazar beneficente")
        post.refresh_from_db()
        self.assertEqual((post.archived_at, post.content, post.likes.count()), (T0, "Texto de Bazar beneficente", 1))
        self.client.force_login(self.clara)
        self.assertNotContains(self.client.get(self.feed_url), "Bazar beneficente")
        self.assertEqual(self.client.get(self.detail_url(post)).status_code, 404)

    def test_feature_30963_exclusao_de_post(self):
        """Feature #30963 — Exclusão de post pelo autor, com confirmação, voltando ao feed (CAs #32400–#32405)."""
        post = self.make_post(self.clara, "Post para apagar")
        delete_url = reverse("social:delete_post", args=[post.pk])
        self.client.force_login(self.casa)
        self.assertNotContains(self.client.get(self.feed_url), f'action="{delete_url}"')
        self.assertEqual(self.client.post(delete_url).status_code, 404)

        self.client.force_login(self.clara)
        feed = self.client.get(self.feed_url).content.decode()
        self.assertIn(f'action="{delete_url}"', feed)
        self.assertIn("Apagar este post?", feed)
        self.assertEqual(self.client.get(delete_url).status_code, 405)
        response = self.client.post(delete_url, follow=True)

        self.assertEqual(response.request["PATH_INFO"], self.feed_url)
        self.assertNotContains(response, "Post para apagar")
        self.assertFalse(Post.objects.filter(pk=post.pk).exists())

    def test_feature_30980_cadastro_de_comentario_em_post(self):
        """Feature #30980 — Cadastro de comentário em post pela página da publicação."""
        post = self.make_post(self.casa, "Arrecadação de livros")
        add_url = reverse("social:add_comment", args=[post.pk])
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(self.detail_url(post)), f'action="{add_url}"')

        response = self.client.post(add_url, {"content": "Posso doar dez livros", "parent_id": ""}, follow=True)

        comment = Comment.objects.get()
        self.assertEqual((comment.post, comment.author, comment.parent), (post, self.clara, None))
        self.assertEqual(response.request["PATH_INFO"], self.detail_url(post))
        self.assertContains(response, f'id="comment-{comment.pk}"')
        self.assertContains(response, "Posso doar dez livros")
        self.assertEqual(self.client.get(self.feed_url).context["posts"][0].comment_count, 1)

    def test_feature_30981_cadastro_de_comentario_em_comentario(self):
        """Feature #30981 — Resposta a um comentário específico (CAs #34276–#34279)."""
        post = self.make_post(self.casa, "Feira de adoção")
        parent = Comment.objects.create(post=post, author=self.joao, content="Quais animais estarão lá?")
        add_url = reverse("social:add_comment", args=[post.pk])
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(self.detail_url(post)), f'href="?reply_to={parent.pk}#comment-form"')
        reply_form = self.client.get(self.detail_url(post), {"reply_to": parent.pk})
        self.assertContains(reply_form, f"Respondendo a <span data-reply-name>{self.joao.name}</span>")
        self.assertContains(reply_form, f'name="parent_id" value="{parent.pk}"')

        empty = self.client.post(add_url, {"content": "   ", "parent_id": parent.pk})
        self.assertEqual(empty.status_code, 400)
        self.assertEqual(Comment.objects.count(), 1)
        response = self.client.post(add_url, {"content": "Cães e gatos", "parent_id": parent.pk}, follow=True)

        reply = Comment.objects.get(parent=parent)
        html = response.content.decode()
        self.assertLess(html.index(f'id="comment-{parent.pk}"'), html.index(f'id="comment-{reply.pk}"'))
        self.assertIn(f'id="comment-{reply.pk}" style="margin-left: 16px"', html)
        self.assertEqual(response.context["post"].comment_count, 2)

    def test_feature_30976_exclusao_de_comentario(self):
        """Feature #30976 — Exclusão de comentário pelo autor do comentário ou do post (CAs #34268–#34271)."""
        post = self.make_post(self.casa, "Sopão solidário")
        own = Comment.objects.create(post=post, author=self.clara, content="Levo os pratos")
        other = Comment.objects.create(post=post, author=self.joao, content="Levo as panelas")
        delete_own = reverse("social:delete_comment", args=[own.pk])
        delete_other = reverse("social:delete_comment", args=[other.pk])
        self.client.force_login(self.clara)
        page = self.client.get(self.detail_url(post))
        self.assertContains(page, f'action="{delete_own}"')
        self.assertNotContains(page, f'action="{delete_other}"')

        response = self.client.post(delete_own, follow=True)
        self.assertEqual(response.request["PATH_INFO"], self.detail_url(post))
        self.assertNotContains(response, "Levo os pratos")
        self.client.force_login(self.casa)
        self.assertContains(self.client.get(self.detail_url(post)), f'action="{delete_other}"')
        response = self.client.post(delete_other, follow=True)

        self.assertContains(response, "Ainda não há comentários.")
        self.assertEqual(response.context["post"].comment_count, 0)
        own.refresh_from_db()
        self.assertEqual(own.content, "")
        self.assertEqual(own.deleted_at, T0)

    def test_feature_30978_consulta_de_comentario(self):
        """Feature #30978 — Consulta de comentários com respostas aninhadas (US #31111)."""
        post = self.make_post(self.casa, "Reforma da creche")
        root = Comment.objects.create(post=post, author=self.joao, content="Quando começa?")
        reply = Comment.objects.create(post=post, author=self.casa, parent=root, content="Na segunda-feira")
        nested = Comment.objects.create(post=post, author=self.joao, parent=reply, content="Obrigado!")
        other_root = Comment.objects.create(post=post, author=self.clara, content="Posso ajudar com a pintura")
        self.client.force_login(self.clara)

        response = self.client.get(self.detail_url(post))

        expected = [(root, 0), (reply, 16), (nested, 32), (other_root, 0)]
        self.assertEqual([(comment.pk, comment.indent) for comment in response.context["comments"]],
                         [(comment.pk, indent) for comment, indent in expected])
        for comment, indent in expected:
            self.assertContains(response, f'id="comment-{comment.pk}" style="margin-left: {indent}px"')
            self.assertContains(response, comment.content)

    def test_feature_34263_listagem_de_comentarios(self):
        """Feature #34263 — Listagem básica de comentários do post (CAs #34259–#34262)."""
        post = self.make_post(self.casa, "Coleta seletiva")
        other_post = self.make_post(self.casa, "Outro post")
        sem_comentarios = self.make_post(self.joao, "Sem comentários")
        first = Comment.objects.create(post=post, author=self.joao, content="Primeiro comentário")
        self.clock.return_value += timedelta(minutes=1)
        second = Comment.objects.create(post=post, author=self.clara, content="Segundo comentário")
        Comment.objects.create(post=other_post, author=self.clara, content="Comentário de outro post")
        self.client.force_login(self.clara)

        response = self.client.get(self.detail_url(post))

        self.assertEqual([comment.pk for comment in response.context["comments"]], [first.pk, second.pk])
        self.assertNotContains(response, "Comentário de outro post")
        self.assertContains(response, self.joao.name)
        self.assertEqual(response.context["post"].comment_count, 2)
        self.assertContains(self.client.get(self.detail_url(sem_comentarios)), "Ainda não há comentários. Comece a conversa!")

    def test_feature_32630_curtida_em_post(self):
        """Feature #32630 — Curtir e descurtir post pelo mesmo botão (CAs #32643–#32646)."""
        post = self.make_post(self.casa, "Plantio de árvores")
        like_url = reverse("social:like_post", args=[post.pk])
        self.client.force_login(self.clara)
        form, action = self.like_form(self.client.get(self.feed_url), post)
        self.assertEqual(action, "like")
        self.assertIn('aria-pressed="false"', form)

        response = self.client.post(like_url, {"action": action}, follow=True)

        form, action = self.like_form(response, post)
        self.assertEqual(action, "unlike")
        self.assertIn('aria-pressed="true"', form)
        self.assertIn("Descurtir", form)
        self.assertContains(response, "1 curtida")
        repeated = self.client.post(like_url, {"action": "like"}, HTTP_ACCEPT="application/json")
        self.assertEqual(repeated.json(), {"liked": True, "count": 1})
        self.assertEqual(PostLike.objects.filter(post=post, user=self.clara).count(), 1)

        response = self.client.post(like_url, {"action": action}, follow=True)
        form, action = self.like_form(response, post)
        self.assertEqual(action, "like")
        self.assertContains(response, "0 curtidas")
        self.assertFalse(PostLike.objects.filter(post=post).exists())

    def test_feature_32647_consulta_de_curtidas_em_post(self):
        """Feature #32647 — Consulta de quem curtiu o post (CAs #34285–#34288)."""
        post = self.make_post(self.casa, "Campanha de doação de sangue")
        for number in range(1, 22):
            user = self.make_user(f"liker{number:02}", f"Pessoa {number:02}")
            like = PostLike.objects.create(post=post, user=user)
            PostLike.objects.filter(pk=like.pk).update(created_at=T0 - timedelta(minutes=30 - number))
        User.objects.filter(username="liker21").update(photo_url="https://example.com/pessoa21.png")
        sem_curtidas = self.make_post(self.joao, "Sem curtidas")
        likes_url = reverse("social:post_likes", args=[post.pk])
        self.client.force_login(self.clara)
        self.assertContains(self.client.get(self.feed_url), f'href="{likes_url}"')

        first = self.client.get(likes_url)
        second = self.client.get(likes_url, {"page": 2})

        self.assertContains(first, "21 curtidas")
        self.assertEqual([like.user.name for like in first.context["page_obj"]], [f"Pessoa {n:02}" for n in range(21, 1, -1)])
        self.assertEqual([like.user.name for like in second.context["page_obj"]], ["Pessoa 01"])
        self.assertContains(first, '<img src="https://example.com/pessoa21.png" alt="Pessoa 21"')
        self.assertContains(self.client.get(reverse("social:post_likes", args=[sem_curtidas.pk])),
                            "Esta publicação ainda não recebeu curtidas.")
