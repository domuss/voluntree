from django import forms

from .models import Comment, Post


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


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={
                "rows": 3, "placeholder": "Escreva um comentário...",
                "class": "w-full rounded-xl border border-slate-300 p-3 text-sm",
            })
        }
