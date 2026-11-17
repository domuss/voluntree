"""Post, Comment e PostLike: regras do modelo e constraints conferidas no banco de teste."""

from datetime import timedelta

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import SimpleTestCase, TestCase, tag

from apps.core.tests import T0, ScenarioMixin, case
from apps.social.models import Comment, Post, PostLike
from apps.user.models import User


@tag("unit")
class PostModelTests(SimpleTestCase):
    def test_texto_do_post_junta_autor_e_titulo(self):
        self.assertEqual(str(Post(author=User(name="Clara"), title="Ação solidária")), "Clara - Ação solidária")


@tag("unit")
class SocialPersistenceTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.post = Post.objects.create(author=self.casa, title="Mutirão", content="Vamos ajudar")

    @case("TC-S1-US31102-CA32126")
    def test_data_automatica_post(self):
        post = Post.objects.create(author=self.clara, title="Título", content="Texto")
        post.refresh_from_db()
        self.assertEqual(post.created_at, T0)
        self.assertEqual(post.author, self.clara)

    def test_data_de_atualizacao_acompanha_a_edicao(self):
        self.clock.return_value = T0 + timedelta(hours=1)
        self.post.content = "Texto revisado"
        self.post.save()
        self.post.refresh_from_db()
        self.assertEqual((self.post.created_at, self.post.updated_at), (T0, T0 + timedelta(hours=1)))

    def test_post_novo_nao_esta_arquivado(self):
        self.assertIsNone(self.post.archived_at)

    def test_posts_sao_ordenados_do_mais_recente_para_o_mais_antigo(self):
        old = Post.objects.create(author=self.clara, title="Antigo", content="Texto")
        Post.objects.filter(pk=old.pk).update(created_at=T0 - timedelta(days=1))
        self.assertEqual(list(Post.objects.all()), [self.post, old])

    @case("TC-S2-US32634-CA32645")
    def test_curtida_repetida_e_impedida_pelo_banco(self):
        PostLike.objects.create(post=self.post, user=self.clara)
        with self.assertRaises(IntegrityError), transaction.atomic():
            PostLike.objects.create(post=self.post, user=self.clara)
        self.assertEqual(PostLike.objects.filter(post=self.post, user=self.clara).count(), 1)

    def test_mesmo_usuario_pode_curtir_posts_diferentes(self):
        other = Post.objects.create(author=self.casa, title="Outro", content="Texto")
        PostLike.objects.create(post=self.post, user=self.clara)
        PostLike.objects.create(post=other, user=self.clara)
        self.assertEqual(PostLike.objects.filter(user=self.clara).count(), 2)

    def test_comentarios_sao_ordenados_por_criacao_e_pk(self):
        later = Comment.objects.create(post=self.post, author=self.clara, content="Depois")
        first = Comment.objects.create(post=self.post, author=self.joao, content="Antes")
        Comment.objects.filter(pk=later.pk).update(created_at=T0 + timedelta(minutes=1))
        same_time = Comment.objects.create(post=self.post, author=self.joao, content="Mesmo horário")
        self.assertEqual(list(self.post.comments.all()), [first, same_time, later])

    def test_resposta_de_outro_post_e_recusada_pelo_modelo(self):
        other = Post.objects.create(author=self.casa, title="Outro", content="Texto")
        parent = Comment.objects.create(post=other, author=self.joao, content="Pai")
        reply = Comment(post=self.post, author=self.clara, parent=parent, content="Resposta")
        with self.assertRaisesMessage(ValidationError, "A resposta deve pertencer ao mesmo post."):
            reply.full_clean()

    def test_excluir_post_remove_comentarios_e_curtidas(self):
        Comment.objects.create(post=self.post, author=self.clara, content="Comentário")
        PostLike.objects.create(post=self.post, user=self.joao)
        self.post.delete()
        self.assertFalse(Comment.objects.exists())
        self.assertFalse(PostLike.objects.exists())
