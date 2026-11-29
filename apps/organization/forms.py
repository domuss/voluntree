from apps.organization.models import Organization, OrganizationPix
from django import forms

from apps.organization.models.event import Event
from apps.volunteer.models.subscription import Subscription


class EventForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        self.curr_org = kwargs.pop("curr_org", None)
        super().__init__(*args, **kwargs)

        if self.curr_org:
            self.fields["organizers"].queryset = Organization.objects.exclude(
                pk=self.curr_org.pk
            )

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

        if event_date and Event(event_date=event_date).has_started:
            raise forms.ValidationError("Data do evento deve ser no futuro")

        return event_date


class CheckInForm(forms.ModelForm):
    class Meta:
        model = Subscription
        fields = []


class OrganizationPixForm(forms.ModelForm):
    key = forms.CharField(label="Chave Pix", max_length=255, strip=False)

    class Meta:
        model = OrganizationPix
        fields = ("key", "beneficiary")

    def clean_key(self):
        key = self.cleaned_data["key"]
        if not key.strip():
            raise forms.ValidationError("Informe a chave Pix.")
        if "\r" in key or "\n" in key:
            raise forms.ValidationError("Informe a chave Pix em uma única linha.")
        return key
