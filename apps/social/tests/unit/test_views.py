"""Funções auxiliares e consultas das views sociais chamadas direto, sem URLs nem templates."""

import json
from datetime import timedelta

from django.core.paginator import Paginator
from django.http import Http404
from django.test import RequestFactory, SimpleTestCase, TestCase, tag
from django.urls import reverse

from apps.core.tests import T0, ScenarioMixin
from apps.social.models import Comment, Post, PostLike
from apps.social.views import (
    annotated_posts, detail_context, page_data, permission_error, profile_data, request_data, visible_post, wants_json,
)
from apps.user.models import User


@tag("unit")
class SocialHelperTests(SimpleTestCase):
    factory = RequestFactory()

    def test_wants_json_pelo_accept_ou_pelo_corpo(self):
        self.assertTrue(wants_json(self.factory.get("/", HTTP_ACCEPT="application/json")))
        self.assertTrue(wants_json(self.factory.post("/", "{}", content_type="application/json")))
        self.assertFalse(wants_json(self.factory.get("/", HTTP_ACCEPT="text/html")))

    def test_request_data_le_objeto_json(self):
        request = self.factory.patch("/", json.dumps({"title": "Novo"}), content_type="application/json")
        self.assertEqual(request_data(request), {"title": "Novo"})

    def test_request_data_recusa_json_que_nao_e_objeto_ou_esta_malformado(self):
        for body in ("[]", "null", '{"title":'):
            with self.subTest(body=body), self.assertRaises(ValueError):
                request_data(self.factory.put("/", body, content_type="application/json"))

    def test_request_data_usa_o_formulario_no_post(self):
        data = request_data(self.factory.post("/", {"content": "Oi", "parent_id": "3"}))
        self.assertEqual((data["content"], data["parent_id"]), ("Oi", "3"))

    def test_request_data_le_formulario_codificado_no_patch(self):
        request = self.factory.patch("/", "title=Novo+t%C3%ADtulo", content_type="application/x-www-form-urlencoded")
        self.assertEqual(request_data(request)["title"], "Novo título")

    def test_erro_de_permissao_em_json(self):
        response = permission_error(self.factory.get("/", HTTP_ACCEPT="application/json"), "Sem permissão.")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(json.loads(response.content), {"error": "Sem permissão."})

    def test_erro_de_permissao_em_html(self):
        response = permission_error(self.factory.get("/"), "Sem permissão.")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.content.decode(), "Sem permissão.")

    def test_dados_da_pagina(self):
        self.assertEqual(page_data(Paginator(range(45), 20).page(2)), {"count": 45, "page": 2, "num_pages": 3})

    def test_resumo_do_perfil_usa_username_quando_nao_ha_nome(self):
        user = User(pk=7, name="", username="clara", photo_url=None, email="clara@example.com")
        self.assertEqual(profile_data(user), {
            "id": 7, "name": "clara", "photo_url": None, "url": reverse("social:user_posts", args=[7]),
        })


@tag("unit")
class SocialQueryTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.post = Post.objects.create(author=self.casa, title="Mutirão", content="Vamos ajudar")

    def comment(self, content, parent=None, author=None, minutes=0):
        comment = Comment.objects.create(post=self.post, author=author or self.clara, parent=parent, content=content)
        Comment.objects.filter(pk=comment.pk).update(created_at=T0 + timedelta(minutes=minutes))
        comment.refresh_from_db()
        return comment

    def context(self, page=None):
        request = RequestFactory().get("/", {"page": page} if page else {})
        return detail_context(request, self.post)

    def test_contadores_nao_se_multiplicam_e_ignoram_comentarios_excluidos(self):
        PostLike.objects.create(post=self.post, user=self.clara)
        PostLike.objects.create(post=self.post, user=self.joao)
        self.comment("Um")
        self.comment("Dois")
        Comment.objects.filter(pk=self.comment("Três").pk).update(deleted_at=T0)
        post = annotated_posts(self.clara).get(pk=self.post.pk)
        self.assertEqual((post.like_count, post.comment_count, post.is_liked), (2, 2, True))
        self.assertFalse(annotated_posts(self.casa).get(pk=self.post.pk).is_liked)

    def test_post_arquivado_so_e_visivel_para_o_autor(self):
        Post.objects.filter(pk=self.post.pk).update(archived_at=T0)
        self.assertEqual(visible_post(self.casa, self.post.pk), self.post)
        with self.assertRaises(Http404):
            visible_post(self.clara, self.post.pk)

    def test_post_ativo_e_visivel_para_todos(self):
        self.assertEqual(visible_post(self.clara, self.post.pk), self.post)

    def test_respostas_ficam_abaixo_do_pai_com_recuo_limitado(self):
        chain = [self.comment("Nível 0", minutes=0)]
        for level in range(1, 6):
            chain.append(self.comment(f"Nível {level}", parent=chain[-1], minutes=level))
        separate = self.comment("Outro comentário", minutes=10)
        context = self.context()
        self.assertEqual([(c.pk, c.indent) for c in context["comments"]],
                         [(c.pk, indent) for c, indent in zip(chain + [separate], (0, 16, 32, 48, 64, 64, 0))])

    def test_pai_de_outra_pagina_aparece_apenas_como_contexto(self):
        first = self.comment("Primeiro", minutes=0)
        for minute in range(1, 20):
            self.comment(f"Comentário {minute}", minutes=minute)
        last = self.comment("Resposta ao primeiro", parent=first, minutes=20)
        context = self.context(page=2)
        self.assertEqual(list(context["page_obj"]), [last])
        self.assertEqual([(c.pk, c.context_only) for c in context["comments"]], [(first.pk, True), (last.pk, False)])

    def test_pai_excluido_continua_como_contexto_da_resposta(self):
        root = self.comment("Pai", minutes=0)
        reply = self.comment("Resposta", parent=root, minutes=1)
        Comment.objects.filter(pk=root.pk).update(content="", deleted_at=T0)
        context = self.context()
        self.assertEqual(list(context["page_obj"]), [reply])
        self.assertEqual([(c.pk, c.context_only) for c in context["comments"]], [(root.pk, True), (reply.pk, False)])
        self.assertIsNotNone(context["comments"][0].deleted_at)

    def test_comentarios_de_outro_post_nao_entram_no_contexto(self):
        other = Post.objects.create(author=self.casa, title="Outro", content="Texto")
        Comment.objects.create(post=other, author=self.clara, content="De outro post")
        own = self.comment("Deste post")
        self.assertEqual([c.pk for c in self.context()["comments"]], [own.pk])
