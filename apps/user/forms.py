from allauth.account.forms import SignupForm as AccountSignupForm
from allauth.socialaccount.forms import SignupForm as SocialSignupForm
from django import forms
from django.db import transaction
from localflavor.br.forms import BRCNPJField, BRCPFField
from stdnum.br import cnpj as cnpj_document, cpf as cpf_document

from apps.organization.models import Organization
from apps.volunteer.models import Volunteer


class ProfileSignupFields(forms.Form):
    """Regras de perfil compartilhadas pelos cadastros local e social."""

    profile_kind = None
    name = forms.CharField(label="Nome", max_length=255)
    profile_type = forms.ChoiceField(
        label="Tipo de conta",
        choices=[("", "Selecione"), ("volunteer", "Voluntário"), ("organization", "Organização")],
    )
    cpf = BRCPFField(label="CPF", required=False)
    cnpj = BRCNPJField(label="CNPJ", required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.profile_kind:
            self.fields.pop("profile_type")
            document = "cpf" if self.profile_kind == "volunteer" else "cnpj"
            self.fields[document].required = True
            self.fields.pop("cnpj" if document == "cpf" else "cpf")

    def clean_cpf(self):
        value = self.cleaned_data.get("cpf")
        if value and Volunteer.objects.filter(
            cpf__in=[cpf_document.compact(value), cpf_document.format(value)]
        ).exists():
            raise forms.ValidationError("Este CPF já está cadastrado.")
        return value

    def clean_cnpj(self):
        value = self.cleaned_data.get("cnpj")
        if not value:
            return value
        value = cnpj_document.format(value)
        if Organization.objects.filter(
            cnpj__in=[value, cnpj_document.compact(value)]
        ).exists():
            raise forms.ValidationError("Este CNPJ já está cadastrado.")
        return value

    def clean(self):
        data = super().clean()
        kind = self.profile_kind or data.get("profile_type")
        if kind:
            document = "cpf" if kind == "volunteer" else "cnpj"
            other = "cnpj" if document == "cpf" else "cpf"
            if not data.get(document) and document not in self.errors:
                self.add_error(document, "Este campo é obrigatório para o tipo escolhido.")
            if data.get(other):
                self.add_error(other, "Informe apenas o documento do tipo escolhido.")
        return data

    @transaction.atomic
    def save(self, request):
        user = super().save(request)
        kind = self.profile_kind or self.cleaned_data["profile_type"]
        if kind == "volunteer":
            Volunteer.objects.create(user=user, cpf=self.cleaned_data["cpf"])
        else:
            Organization.objects.create(user=user, cnpj=self.cleaned_data["cnpj"])
        request.session.pop("signup_profile_type", None)
        return user


class BaseSignUpForm(ProfileSignupFields, AccountSignupForm):
    pass


class VolunteerSignUpForm(BaseSignUpForm):
    profile_kind = "volunteer"


class OrganizationSignUpForm(BaseSignUpForm):
    profile_kind = "organization"


class SocialSignUpForm(ProfileSignupFields, SocialSignupForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.email_conflict = False
        # A confirmação do provedor pertence ao endereço recebido.
        if self.sociallogin.user.email:
            self.fields["email"].disabled = True

    def validate_unique_email(self, value):
        try:
            return super().validate_unique_email(value)
        except forms.ValidationError:
            self.email_conflict = True
            raise forms.ValidationError(
                "Este e-mail já está em uso. Entre na sua conta e acesse Contas conectadas para vincular o provedor."
            )
