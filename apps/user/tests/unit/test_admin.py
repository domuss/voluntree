"""Admin de usuários: formulários, coluna de tipo, filtro e permissões, sem passar pelas páginas do admin."""

from django.contrib.admin.sites import AdminSite
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, TestCase, override_settings, tag

from apps.core.tests import PASSWORD, WithoutExampleDataMixin
from apps.organization.models import Organization
from apps.user.admin import ProfileTypeFilter, UserAdmin
from apps.user.admin_forms import AdminUserChangeForm, AdminUserCreationForm
from apps.user.models import User
from apps.volunteer.models import Volunteer


@tag("unit")
class UserAdminDisplayTests(SimpleTestCase):
    def setUp(self):
        self.admin = UserAdmin(User, AdminSite())

    def test_tipo_voluntario(self):
        user = User(username="clara")
        Volunteer(user=user, cpf="529.982.247-25")
        self.assertEqual(self.admin.profile_type(user), "Voluntário")

    def test_tipo_organizacao(self):
        user = User(username="casa")
        Organization(user=user, cnpj="11.222.333/0001-81")
        self.assertEqual(self.admin.profile_type(user), "Organização")

    def test_tipo_sem_perfil(self):
        self.assertEqual(self.admin.profile_type(User(username="admin")), "Sem perfil")

    def test_situacao_so_e_editavel_na_criacao(self):
        self.assertEqual(self.admin.get_readonly_fields(None), ())
        self.assertIn("is_active", self.admin.get_readonly_fields(None, User()))
        self.assertIn("profile_type", self.admin.get_readonly_fields(None, User()))

    def test_exclusao_fisica_nunca_e_permitida(self):
        self.assertFalse(self.admin.has_delete_permission(None))
        self.assertFalse(self.admin.has_delete_permission(None, User()))

    def test_acoes_de_desativar_e_reativar_estao_registradas(self):
        self.assertEqual(self.admin.actions, ("deactivate_users", "reactivate_users"))


@tag("unit")
@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ProfileTypeFilterTests(WithoutExampleDataMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.clara = User.objects.create_user(username="clara", name="Clara", email="clara@example.com", password=PASSWORD)
        Volunteer.objects.create(user=cls.clara, cpf="529.982.247-25")
        cls.casa = User.objects.create_user(username="casa", name="Casa", email="casa@example.com", password=PASSWORD)
        Organization.objects.create(user=cls.casa, cnpj="11.222.333/0001-81")
        cls.sem_perfil = User.objects.create_user(username="sem", name="Sem", email="sem@example.com", password=PASSWORD)

    def filtered(self, value=None):
        params = {"profile_type": [value]} if value else {}
        profile_filter = ProfileTypeFilter(None, params, User, UserAdmin(User, AdminSite()))
        return set(profile_filter.queryset(None, User.objects.all()))

    def test_filtra_voluntarios(self):
        self.assertEqual(self.filtered("volunteer"), {self.clara})

    def test_filtra_organizacoes(self):
        self.assertEqual(self.filtered("organization"), {self.casa})

    def test_filtra_contas_sem_perfil(self):
        self.assertEqual(self.filtered("none"), {self.sem_perfil})

    def test_sem_filtro_retorna_todos(self):
        self.assertEqual(self.filtered(), {self.clara, self.casa, self.sem_perfil})


@tag("unit")
@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class AdminUserFormTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.clara = User.objects.create_user(username="clara", name="Clara", email="clara@example.com", password=PASSWORD)
        Volunteer.objects.create(user=cls.clara, cpf="52998224725")

    def creation(self, **overrides):
        data = {"name": "Nova", "email": "nova@example.com", "username": "nova", "password1": PASSWORD,
                "password2": PASSWORD, "profile_type": "", "cpf": "", "cnpj": ""}
        return AdminUserCreationForm({**data, **overrides})

    def test_voluntario_exige_cpf(self):
        form = self.creation(profile_type="volunteer")
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["cpf"], ["Este campo é obrigatório para o tipo escolhido."])

    def test_organizacao_exige_cnpj(self):
        form = self.creation(profile_type="organization")
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["cnpj"], ["Este campo é obrigatório para o tipo escolhido."])

    def test_documento_de_outro_tipo_e_recusado(self):
        form = self.creation(profile_type="volunteer", cpf="93541134780", cnpj="12345678000195")
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["cnpj"], ["Informe apenas o documento do tipo escolhido."])

    def test_documento_ja_cadastrado_e_recusado(self):
        form = self.creation(profile_type="volunteer", cpf="52998224725")
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["cpf"], ["Este documento já está cadastrado."])

    def test_criacao_com_perfil_grava_usuario_e_perfil(self):
        form = self.creation(profile_type="organization", cnpj="12345678000195")
        self.assertTrue(form.is_valid(), form.errors)
        user = form.save()
        self.assertTrue(user.check_password(PASSWORD))
        self.assertTrue(Organization.objects.filter(user=user).exists())
        self.assertFalse(Volunteer.objects.filter(user=user).exists())

    def test_criacao_sem_perfil_grava_somente_usuario(self):
        form = self.creation()
        self.assertTrue(form.is_valid(), form.errors)
        user = form.save()
        self.assertFalse(Volunteer.objects.filter(user=user).exists())
        self.assertFalse(Organization.objects.filter(user=user).exists())

    def test_email_repetido_e_recusado_sem_diferenciar_maiusculas(self):
        form = self.creation(email="CLARA@example.com")
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_edicao_aceita_o_proprio_email_normalizado(self):
        form = AdminUserChangeForm(instance=self.clara)
        form.cleaned_data = {"email": " CLARA@Example.com "}
        self.assertEqual(form.clean_email(), "clara@example.com")

    def test_edicao_recusa_email_de_outra_conta(self):
        User.objects.create_user(username="casa", name="Casa", email="casa@example.com", password=PASSWORD)
        form = AdminUserChangeForm(instance=self.clara)
        form.cleaned_data = {"email": "CASA@example.com"}
        with self.assertRaisesMessage(ValidationError, "Este e-mail já está em uso."):
            form.clean_email()
