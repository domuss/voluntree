from django import forms
from apps.user.models.user import User
from apps.volunteer.models.volunteer import Volunteer
from apps.organization.models import Organization
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from stdnum.br import cnpj as cnpj_document
from localflavor.br.forms import (
    BRCPFField,
    BRCNPJField,
)


class BaseSignUpForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("name", "email", "username")
        # password1 e password2 já vêm do UserCreationForm, não precisa listar

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Este e-mail já está em uso.")
        return email


class VolunteerSignUpForm(BaseSignUpForm):
    cpf = BRCPFField(label="CPF")

    def clean_cpf(self):
        cpf = self.cleaned_data["cpf"]
        if Volunteer.objects.filter(cpf=cpf).exists():
            raise forms.ValidationError("Este CPF já está cadastrado.")
        return cpf

    @transaction.atomic
    def save(self, commit=True):
        user = super().save()  # UserCreationForm: cria o User com a senha já em hash
        Volunteer.objects.create(user=user, cpf=self.cleaned_data["cpf"])
        return user


class OrganizationSignUpForm(BaseSignUpForm):
    cnpj = BRCNPJField(label="CNPJ")

    def clean_cnpj(self):
        cnpj = cnpj_document.format(self.cleaned_data["cnpj"])
        if Organization.objects.filter(
            cnpj__in=[cnpj, cnpj_document.compact(cnpj)]
        ).exists():
            raise forms.ValidationError("Este CNPJ já está cadastrado.")
        return cnpj

    @transaction.atomic
    def save(self, commit=True):
        user = super().save()
        Organization.objects.create(user=user, cnpj=self.cleaned_data["cnpj"])
        return user
