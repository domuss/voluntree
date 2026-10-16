from django import forms
from django.utils import timezone

from apps.organization.models.event import Event
from apps.volunteer.models.subscription import Subscription


class EventForm(forms.ModelForm):
    event_date = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            attrs={
                "type": "datetime-local",
                "step": "60",
                "placeholder": "Data e hora",
            },
            format="%Y-%m-%dT%H:%M",
        ),
        label="Data do evento",
    )
    continue_editing = forms.BooleanField(
        initial=False,
        required=False,
        widget=forms.HiddenInput(attrs={"id": "continue_editing"}),
    )
    create_more = forms.BooleanField(
        initial=False,
        required=False,
        widget=forms.HiddenInput(attrs={"id": "create_more"}),
    )

    class Meta:
        model = Event
        fields = [
            "title",
            "description",
            "local",
            "spots",
            "event_date",
            "duration",
            "organizers",
            "continue_editing",
            "create_more",
            "check_in_activated",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Título do evento"}),
            "description": forms.Textarea(
                attrs={
                    "placeholder": (
                        "Descreva o objetivo, atividades e orientações do evento"
                    )
                }
            ),
            "local": forms.TextInput(
                attrs={"placeholder": "Endereço ou ponto de encontro"}
            ),
            "spots": forms.NumberInput(attrs={"placeholder": "0"}),
            "duration": forms.NumberInput(attrs={"placeholder": "Horas"}),
        }

    def clean_event_date(self):
        event_date = self.cleaned_data.get("event_date")

        if event_date and timezone.now() > event_date:
            raise forms.ValidationError("Data do evento deve ser no futuro")

        return event_date


class CheckInForm(forms.ModelForm):
    class Meta:
        model = Subscription
        fields = []
