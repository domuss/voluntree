from django import forms
from django.utils import timezone

from apps.organization.models.event import Event


class EventForm(forms.ModelForm):
    event_date = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            attrs={
                "type": "datetime-local",
                "step": "60",
            },
            format="%Y-%m-%dT%H:%M",
        ),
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
        ]

    def clean_event_date(self):
        event_date = self.cleaned_data.get("event_date")

        if event_date and timezone.now() > event_date:
            raise forms.ValidationError("Data do evento deve ser no futuro")

        return event_date
