from allauth.account.models import EmailAddress
from django import forms
from django.db import transaction

from .models import User


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("name", "email")
        labels = {"name": "Nome", "email": "E-mail"}

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Informe seu nome.")
        return name

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if (User.objects.exclude(pk=self.instance.pk).filter(email__iexact=email).exists()
                or EmailAddress.objects.exclude(user=self.instance).filter(email__iexact=email).exists()):
            raise forms.ValidationError("Este e-mail já está em uso.")
        return email

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit and "email" in self.changed_data:
            # A confirmação do endereço anterior não vale para o novo endereço.
            EmailAddress.objects.filter(user=user, primary=True).update(primary=False)
            address, _ = EmailAddress.objects.get_or_create(
                user=user, email=user.email, defaults={"verified": False}
            )
            address.primary = True
            address.save(update_fields=["primary"])
        return user
