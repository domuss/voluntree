"""Validação de conteúdo sem banco, sessão ou cliente HTTP."""

from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, tag

from apps.social.forms import CommentForm, PostForm
from apps.social.models import Comment


@tag("unit")
class SocialUnitTests(SimpleTestCase):
    def test_conteudo_vazio_e_recusado(self):
        """SPEC-S1-US31102-CA32125 / V01."""
        form = PostForm({"title": "Ação solidária", "content": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_conteudo_so_com_espacos_e_recusado(self):
        """SPEC-S1-US31102-CA32125 / V02."""
        form = PostForm({"title": "Ação solidária", "content": "   "})
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_titulo_150_e_conteudo_1000_sao_aceitos(self):
        """SPEC-S1-US31102-limites-post / V01."""
        form = PostForm({"title": "T" * 150, "content": "C" * 1000})
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(len(form.cleaned_data["title"]), 150)
        self.assertEqual(len(form.cleaned_data["content"]), 1000)

    def test_titulo_com_151_caracteres_e_recusado(self):
        """SPEC-S1-US31102-limites-post / V02."""
        form = PostForm({"title": "T" * 151, "content": "Texto"})
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_conteudo_com_1001_caracteres_e_recusado(self):
        """SPEC-S1-US31102-limites-post / V03."""
        form = PostForm({"title": "Título", "content": "C" * 1001})
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_titulo_so_com_espacos_e_recusado(self):
        """SPEC-S1-US31102-limites-post / V04."""
        form = PostForm({"title": "   ", "content": "Texto"})
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_resposta_nao_pode_apontar_para_outro_post(self):
        parent = Comment(pk=20, post_id=2)
        reply = Comment(post_id=1, parent=parent, content="Resposta")
        with self.assertRaises(ValidationError) as error:
            reply.clean()
        self.assertIn("parent", error.exception.message_dict)

    def test_resposta_ao_mesmo_post_e_valida(self):
        parent = Comment(pk=20, post_id=1)
        reply = Comment(post_id=1, parent=parent, content="Resposta")
        self.assertIsNone(reply.clean())

    def test_comentario_vazio_ou_so_com_espacos_e_recusado(self):
        for content in ("", "   "):
            with self.subTest(content=content):
                form = CommentForm({"content": content})
                self.assertFalse(form.is_valid())
                self.assertIn("content", form.errors)

    def test_comentario_com_1000_caracteres_e_aceito(self):
        form = CommentForm({"content": "C" * 1000})
        self.assertTrue(form.is_valid(), form.errors)

    def test_comentario_com_1001_caracteres_e_recusado(self):
        form = CommentForm({"content": "C" * 1001})
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_comentario_so_recebe_o_texto_do_usuario(self):
        self.assertEqual(list(CommentForm().fields), ["content"])
        self.assertEqual(list(PostForm().fields), ["title", "content"])
