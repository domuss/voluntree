"""Formulários de cadastro: limpeza isolada com ORM simulado e validação completa no banco de teste."""

from unittest.mock import patch

from django.core.exceptions import ValidationError
from django.test import RequestFactory, SimpleTestCase, TestCase, tag
from allauth.core import context

from apps.core.tests import PASSWORD, ScenarioMixin, case
from apps.organization.models import Organization
from apps.user.forms import BaseSignUpForm, OrganizationSignUpForm, VolunteerSignUpForm
from apps.user.models import User
from apps.volunteer.models import Volunteer


@tag("unit")
class SignupFormUnitTests(SimpleTestCase):
    def test_email_e_normalizado_antes_da_consulta(self):
        form = BaseSignUpForm()
        form.cleaned_data = {"email": "NOVO@EXAMPLE.COM"}
        with patch.object(form, "validate_unique_email", return_value="novo@example.com") as validate:
            self.assertEqual(form.clean_email(), "novo@example.com")
        validate.assert_called_once_with("novo@example.com")

    def test_email_existente_produz_erro_no_formulario(self):
        form = BaseSignUpForm()
        form.cleaned_data = {"email": "CLARA@EXAMPLE.COM"}
        with patch.object(form, "validate_unique_email", side_effect=ValidationError("E-mail em uso")):
            with self.assertRaises(ValidationError):
                form.clean_email()

    def test_cnpj_consulta_formatos_numerico_e_mascarado(self):
        form = OrganizationSignUpForm()
        form.cleaned_data = {"cnpj": "11222333000181"}
        with patch.object(Organization.objects, "filter", autospec=True) as query:
            query.return_value.exists.return_value = False
            self.assertEqual(form.clean_cnpj(), "11.222.333/0001-81")
        query.assert_called_once_with(cnpj__in=["11.222.333/0001-81", "11222333000181"])

    def test_cnpj_existente_produz_erro_no_formulario(self):
        form = OrganizationSignUpForm()
        form.cleaned_data = {"cnpj": "11.222.333/0001-81"}
        with patch.object(Organization.objects, "filter", autospec=True) as query:
            query.return_value.exists.return_value = True
            with self.assertRaisesMessage(ValidationError, "CNPJ já está cadastrado"):
                form.clean_cnpj()

    def test_cpf_existente_produz_erro_no_formulario(self):
        form = VolunteerSignUpForm()
        form.cleaned_data = {"cpf": "529.982.247-25"}
        with patch.object(Volunteer.objects, "filter", autospec=True) as query:
            query.return_value.exists.return_value = True
            with self.assertRaisesMessage(ValidationError, "CPF já está cadastrado"):
                form.clean_cpf()
        query.assert_called_once_with(cpf__in=["52998224725", "529.982.247-25"])

    def test_formularios_pedem_os_campos_do_cadastro(self):
        common = ["name", "email", "username", "password1", "password2"]
        self.assertCountEqual(VolunteerSignUpForm().fields, [*common, "cpf"])
        self.assertCountEqual(OrganizationSignUpForm().fields, [*common, "cnpj"])


@tag("unit")
class CadastroFormTests(ScenarioMixin, TestCase):
    """Formulários completos e constraints com banco real, sem simular ORM."""

    def save_form(self, form):
        request = RequestFactory().get("/")
        request.session = {}
        with context.request_context(request):
            return form.save(request)

    def test_cadastro_de_voluntario_cria_usuario_com_senha_em_hash_e_perfil(self):
        form = VolunteerSignUpForm(self.signup_data())
        self.assertTrue(form.is_valid(), form.errors)
        user = self.save_form(form)
        self.assertNotEqual(user.password, PASSWORD)
        self.assertTrue(user.check_password(PASSWORD))
        self.assertEqual(Volunteer.objects.get(user=user).cpf, "93541134780")
        self.assertFalse(Organization.objects.filter(user=user).exists())

    def test_cadastro_de_organizacao_grava_cnpj_formatado(self):
        form = OrganizationSignUpForm(self.signup_data("organization"))
        self.assertTrue(form.is_valid(), form.errors)
        user = self.save_form(form)
        self.assertEqual(Organization.objects.get(user=user).cnpj, "12.345.678/0001-95")
        self.assertFalse(Volunteer.objects.filter(user=user).exists())

    def test_email_e_gravado_em_minusculas(self):
        form = VolunteerSignUpForm(self.signup_data(email="Novo@Example.COM"))
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(self.save_form(form).email, "novo@example.com")


def signup_validation_test(kind, variation, overrides, field):
    identifier = "SPEC-S1-US31140-validacoes-cadastro" if kind == "volunteer" else "SPEC-S2-US31141-validacoes-cadastro"
    @case(identifier, variation)
    def check(self):
        profile = Volunteer if kind == "volunteer" else Organization
        if kind == "organization" and variation in ("V07", "V08"):
            self.org.cnpj = "11222333000181" if variation == "V07" else "11.222.333/0001-81"
            self.org.save()
        before = (User.objects.count(), profile.objects.count())
        form_class = VolunteerSignUpForm if kind == "volunteer" else OrganizationSignUpForm
        form = form_class(self.signup_data(kind, **overrides))
        self.assertFalse(form.is_valid())
        self.assertIn(field, form.errors)
        self.assertEqual((User.objects.count(), profile.objects.count()), before)
    return check


volunteer_invalid = [
    ({"cpf": "11111111111"}, "cpf"), ({"cpf": "52998224725"}, "cpf"),
    ({"email": "CLARA@EXAMPLE.COM"}, "email"), ({"username": ""}, "username"),
    ({"password2": "diferente"}, "password2"), ({"password1": "123", "password2": "123"}, "password1"),
    ({"name": ""}, "name"), ({"email": "sem-arroba"}, "email"),
]
organization_invalid = [
    ({"cnpj": "11111111111111"}, "cnpj"), ({"cnpj": "11222333000181"}, "cnpj"),
    ({"email": "ONG@EXAMPLE.COM"}, "email"), ({"password2": "diferente"}, "password2"),
    ({"username": ""}, "username"), ({"password1": "123", "password2": "123"}, "password1"),
    ({"cnpj": "11.222.333/0001-81"}, "cnpj"), ({"cnpj": "11222333000181"}, "cnpj"),
]
for kind, invalid in [("volunteer", volunteer_invalid), ("organization", organization_invalid)]:
    for number, (overrides, field) in enumerate(invalid, 1):
        variation = f"V{number:02d}"
        setattr(CadastroFormTests, f"test_cadastro_{kind}_{variation}", signup_validation_test(kind, variation, overrides, field))
