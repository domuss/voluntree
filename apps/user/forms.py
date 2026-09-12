from django import forms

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