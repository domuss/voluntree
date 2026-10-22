"""Modelos de conta: regras do próprio modelo e constraints conferidas no banco de teste."""

from django.db import IntegrityError, transaction
from django.test import SimpleTestCase, TestCase, tag

from apps.core.tests import T0, ScenarioMixin, case
from apps.organization.models import Organization
from apps.user.models import Follow, User
from apps.volunteer.models import Volunteer


@tag("unit")
class UserModelTests(SimpleTestCase):
    def test_texto_do_usuario_e_o_nome(self):
        self.assertEqual(str(User(name="Clara Almeida", username="clara")), "Clara Almeida")

    def test_usuario_sem_perfil_nao_e_organizacao(self):
        self.assertFalse(User(username="sem_perfil").is_organization)

    def test_usuario_com_perfil_de_organizacao_e_organizacao(self):
        user = User(username="casa")
        Organization(user=user, cnpj="11.222.333/0001-81")
        self.assertTrue(user.is_organization)

    def test_voluntario_nao_e_organizacao(self):
        user = User(username="clara")
        Volunteer(user=user, cpf="529.982.247-25")
        self.assertFalse(user.is_organization)

    def test_login_e_feito_pelo_email(self):
        self.assertEqual(User.USERNAME_FIELD, "email")
        self.assertEqual(User.REQUIRED_FIELDS, ["username", "name"])


@tag("unit")
class FollowConstraintTests(ScenarioMixin, TestCase):
    """Constraints reais do Follow; cada violação fica isolada em um savepoint."""

    @case("TC-S2-US31116-CA32612")
    def test_constraint_auto_seguimento(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Follow.objects.create(follower=self.clara, followed=self.clara)
        self.assertFalse(Follow.objects.filter(follower=self.clara, followed=self.clara).exists())

    @case("TC-S2-US31116-CA32613")
    def test_constraint_seguimento_duplicado(self):
        Follow.objects.create(follower=self.clara, followed=self.casa)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Follow.objects.create(follower=self.clara, followed=self.casa)
        self.assertEqual(Follow.objects.filter(follower=self.clara, followed=self.casa).count(), 1)

    def test_seguir_tem_direcao_e_nao_cria_relacao_inversa(self):
        Follow.objects.create(follower=self.clara, followed=self.casa)
        self.assertEqual(list(self.clara.following.values_list("followed", flat=True)), [self.casa.pk])
        self.assertEqual(list(self.casa.followers.values_list("follower", flat=True)), [self.clara.pk])
        self.assertFalse(self.casa.following.exists())

    def test_seguimento_inverso_e_outro_vinculo_valido(self):
        Follow.objects.create(follower=self.clara, followed=self.casa)
        Follow.objects.create(follower=self.casa, followed=self.clara)
        self.assertEqual(Follow.objects.count(), 2)

    def test_data_do_seguimento_e_automatica(self):
        self.assertEqual(Follow.objects.create(follower=self.clara, followed=self.casa).created_at, T0)
