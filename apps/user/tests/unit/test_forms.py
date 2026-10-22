"""Limpeza de dados isolada; a unicidade real é verificada em functional."""

from unittest.mock import patch

from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, tag

from apps.organization.models import Organization
from apps.user.forms import BaseSignUpForm, OrganizationSignUpForm
from apps.user.models import User


@tag("unit")
class SignupFormUnitTests(SimpleTestCase):
    def test_email_e_normalizado_antes_da_consulta(self):
        form = BaseSignUpForm()
        form.cleaned_data = {"email": "NOVO@EXAMPLE.COM"}
        with patch.object(User.objects, "filter", autospec=True) as query:
            query.return_value.exists.return_value = False
            self.assertEqual(form.clean_email(), "novo@example.com")
        query.assert_called_once_with(email__iexact="novo@example.com")

    def test_email_existente_produz_erro_no_formulario(self):
        form = BaseSignUpForm()
        form.cleaned_data = {"email": "CLARA@EXAMPLE.COM"}
        with patch.object(User.objects, "filter", autospec=True) as query:
            query.return_value.exists.return_value = True
            with self.assertRaisesMessage(ValidationError, "e-mail já está em uso"):
                form.clean_email()
        query.assert_called_once_with(email__iexact="clara@example.com")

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
