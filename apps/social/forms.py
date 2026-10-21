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
                "rows": 2, "placeholder": "Escreva um comentário...",
                "class": "block w-full resize-y rounded-lg border border-slate-200 bg-slate-50 px-3 py-2 text-sm leading-5 focus:border-emerald-500 focus:outline-none",
            })
        }
