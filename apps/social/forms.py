from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content"]
        labels = {"title": "", "content": ""}
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Título"}),
            "content": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Compartilhe algo com a comunidade..."}
            ),
        }
