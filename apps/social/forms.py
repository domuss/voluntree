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


class FeedFilterForm(forms.Form):
    q = forms.CharField(required=False, max_length=150, label="Buscar publicações")
    order = forms.ChoiceField(required=False, label="Ordenar por", choices=[
        ("newest", "Mais recentes"), ("oldest", "Mais antigas"),
        ("relevance", "Relevância da busca"),
    ])
    date_from = forms.DateField(required=False, label="De", widget=forms.DateInput(attrs={"type": "date"}))
    date_to = forms.DateField(required=False, label="Até", widget=forms.DateInput(attrs={"type": "date"}))

    def clean(self):
        data = super().clean()
        if data.get("date_from") and data.get("date_to") and data["date_from"] > data["date_to"]:
            raise forms.ValidationError("A data inicial deve ser anterior ou igual à data final.")
        return data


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
