from django import forms
from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django.db import transaction
from localflavor.br.forms import BRCNPJField, BRCPFField

from apps.organization.models import Organization
from apps.volunteer.models import Volunteer
from .models import User


class UniqueEmailMixin:
    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        users = User.objects.filter(email__iexact=email)
        if self.instance.pk:
            users = users.exclude(pk=self.instance.pk)
        if users.exists():
            raise forms.ValidationError("Este e-mail já está em uso.")
        return email


class AdminUserChangeForm(UniqueEmailMixin, UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = User
        fields = "__all__"


class AdminUserCreationForm(UniqueEmailMixin, UserCreationForm):
    profile_type = forms.ChoiceField(
        label="Tipo", choices=[("", "Sem perfil"), ("volunteer", "Voluntário"),
                               ("organization", "Organização")], required=False,
    )
    cpf = BRCPFField(label="CPF", required=False)
    cnpj = BRCNPJField(label="CNPJ", required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("name", "email", "username")

    def clean(self):
        data = super().clean()
        for kind, field, model in [("volunteer", "cpf", Volunteer),
                                   ("organization", "cnpj", Organization)]:
            value = data.get(field)
            if data.get("profile_type") == kind:
                if not value and field not in self.errors:
                    self.add_error(field, "Este campo é obrigatório para o tipo escolhido.")
                elif value and model.objects.filter(**{field: value}).exists():
                    self.add_error(field, "Este documento já está cadastrado.")
            elif value:
                self.add_error(field, "Informe apenas o documento do tipo escolhido.")
        return data

    def save_profile(self, user):
        if self.cleaned_data.get("profile_type") == "volunteer":
            Volunteer.objects.create(user=user, cpf=self.cleaned_data["cpf"])
        elif self.cleaned_data.get("profile_type") == "organization":
            Organization.objects.create(user=user, cnpj=self.cleaned_data["cnpj"])

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            self.save_profile(user)
        return user
