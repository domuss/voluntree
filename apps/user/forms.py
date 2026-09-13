from django import forms
from apps.user.models.user import User
from apps.volunteer.models.volunteer import Volunteer
from apps.organization.models import Organization
from django.db import transaction


class VolunteerSignUpForm(forms.Form):
    name = forms.CharField(max_length=255)
    email = forms.EmailField()
    username = forms.CharField(max_length=100)
    cpf = forms.CharField(max_length=14)
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password1") != cleaned_data.get("password2"):
            raise forms.ValidationError("As senhas não coincidem.")
        return cleaned_data

    @transaction.atomic
    def save(self):
        data = self.cleaned_data
        user = User.objects.create_user(
            name = data["email"],
            username=data["username"],
            email=data["email"],
            password=data["password1"]
        )
        Volunteer.objects.create(user=user, cpf=data["cpf"])
        return user


class OrganizationSignUpForm(forms.Form):
    name = forms.CharField(max_length=255)
    email = forms.EmailField()
    username = forms.CharField(max_length=100)
    cnpj = forms.CharField(max_length=20)
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password1") != cleaned_data.get("password2"):
            raise forms.ValidationError("As senhas não coincidem.")
        return cleaned_data

    @transaction.atomic
    def save(self):
        data = self.cleaned_data
        user = User.objects.create_user(
            name = data["email"],
            username=data["username"],
            email=data["email"],
            password=data["password1"]
        )
        Organization.objects.create(user=user, cnpj=data["cnpj"])
        return user
