from datetime import timedelta
from pathlib import Path

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.organization.forms import EventForm
from apps.organization.models import Organization
from apps.organization.models.event import Event
from apps.user.models import User
from apps.volunteer.models import Volunteer


class EventTestCase(TestCase):
    def create_user(self, username, email, name):
        return User.objects.create_user(
            username=username,
            email=email,
            name=name,
            password="senha-forte-123",
        )

    def create_organization(self, username="ong", cnpj="11.222.333/0001-81"):
        user = self.create_user(username, f"{username}@example.com", f"ONG {username}")
        return Organization.objects.create(user=user, cnpj=cnpj)

    def create_volunteer(self, username="voluntario", cpf="529.982.247-25"):
        user = self.create_user(username, f"{username}@example.com", f"Voluntario {username}")
        return Volunteer.objects.create(user=user, cpf=cpf)

    def create_event(self, title="Mutirao", organizer=None, event_date=None, **kwargs):
        organizer = organizer or self.create_organization()
        event = Event.objects.create(
            title=title,
            description=kwargs.get("description", f"Descricao de {title}"),
            local=kwargs.get("local", "Rua das Flores, 123"),
            spots=kwargs.get("spots", 10),
            duration=kwargs.get("duration", 4),
            event_date=event_date or timezone.now() + timedelta(days=7),
        )
        event.organizers.add(organizer)
        return event

    def valid_event_form_data(self, organizer, title="Mutirao solidario", **overrides):
        data = {
            "title": title,
            "description": "Descricao completa do evento",
            "local": "Rua das Flores, 123",
            "spots": "12",
            "event_date": (timezone.now() + timedelta(days=10)).strftime("%Y-%m-%dT%H:%M"),
            "duration": "3",
            "organizers": [str(organizer.pk)],
            "continue_editing": "",
        }
        data.update(overrides)
        return data


class ProjectConfigurationTests(TestCase):
    def test_uv_configuration_files_exist(self):
        root = Path(__file__).resolve().parents[2]

        self.assertTrue((root / "pyproject.toml").exists())
        self.assertTrue((root / ".python-version").exists())
        self.assertTrue((root / "uv.lock").exists())


class EventFormTests(EventTestCase):
    def test_event_form_contains_expected_fields_and_hidden_continue_editing(self):
        form = EventForm()

        self.assertEqual(
            list(form.fields),
            [
                "title",
                "description",
                "local",
                "spots",
                "event_date",
                "duration",
                "organizers",
                "continue_editing",
            ],
        )
        self.assertIn("continue_editing", [field.name for field in form.hidden_fields()])
        rendered_field = str(form["continue_editing"])
        self.assertIn('type="hidden"', rendered_field)
        self.assertIn('name="continue_editing"', rendered_field)
        self.assertIn('id="continue_editing"', rendered_field)

    def test_event_date_uses_visual_datetime_picker(self):
        form = EventForm()

        self.assertEqual(form.fields["event_date"].widget.input_type, "datetime-local")

    def test_duration_field_informs_hours(self):
        form = EventForm()

        self.assertEqual(form.fields["duration"].widget.attrs["placeholder"], "Horas")

    def test_past_event_date_is_invalid(self):
        organizer = self.create_organization()
        form = EventForm(
            data=self.valid_event_form_data(
                organizer,
                event_date=(timezone.now() - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M"),
            )
        )

        self.assertFalse(form.is_valid())
        self.assertIn("event_date", form.errors)


class EventListTests(EventTestCase):
    def setUp(self):
        self.organization = self.create_organization("principal", "11.222.333/0001-81")
        self.other_organization = self.create_organization("outra", "22.333.444/0001-55")
        self.active_event = self.create_event("Evento ativo", organizer=self.organization)
        self.other_event = self.create_event("Evento de outra ONG", organizer=self.other_organization)
        self.finished_event = self.create_event(
            "Evento encerrado",
            organizer=self.organization,
            event_date=timezone.now() - timedelta(days=2),
        )

    def test_event_list_requires_login(self):
        response = self.client.get(reverse("event:list_events"))

        self.assertRedirects(
            response,
            f"{reverse('user:login')}?next={reverse('event:list_events')}",
        )

    def test_event_list_displays_active_events_with_basic_information(self):
        self.client.force_login(self.organization.user)

        response = self.client.get(reverse("event:list_events"))

        self.assertContains(response, "Evento ativo")
        self.assertContains(response, "Rua das Flores, 123")
        self.assertContains(response, "4h")
        self.assertContains(response, "Aberto")
        self.assertNotContains(response, "Evento encerrado")

    def test_event_list_allows_access_to_details(self):
        self.client.force_login(self.organization.user)

        response = self.client.get(reverse("event:list_events"))

        self.assertContains(response, self.active_event.get_absolute_url())
        self.assertContains(response, f'aria-label="Ver detalhes de {self.active_event.title}"')

    def test_event_list_does_not_show_management_actions(self):
        self.client.force_login(self.organization.user)

        response = self.client.get(reverse("event:list_events"))

        self.assertNotContains(response, reverse("event:edit_event", args=[self.active_event.slug]))
        self.assertNotContains(response, reverse("event:delete_event", args=[self.active_event.slug]))

    def test_my_events_lists_only_events_from_authenticated_organization(self):
        self.client.force_login(self.organization.user)

        response = self.client.get(reverse("event:list_my_events"))

        self.assertContains(response, "Evento ativo")
        self.assertContains(response, "Evento encerrado")
        self.assertNotContains(response, "Evento de outra ONG")

    def test_my_events_shows_create_edit_and_delete_actions(self):
        self.client.force_login(self.organization.user)

        response = self.client.get(reverse("event:list_my_events"))

        self.assertContains(response, reverse("event:create_event"))
        self.assertContains(response, reverse("event:edit_event", args=[self.active_event.slug]))
        self.assertContains(response, reverse("event:delete_event", args=[self.active_event.slug]))

    def test_empty_my_events_informs_user_and_offers_create_action(self):
        empty_organization = self.create_organization("vazia", "33.444.555/0001-99")
        self.client.force_login(empty_organization.user)

        response = self.client.get(reverse("event:list_my_events"))

        self.assertContains(response, "Nenhum evento cadastrado")
        self.assertContains(response, reverse("event:create_event"))


class EventDetailsTests(EventTestCase):
    def setUp(self):
        self.organization = self.create_organization()
        self.event = self.create_event(spots=2, organizer=self.organization)
        self.volunteer = self.create_volunteer()
        self.event.participants.add(self.volunteer)

    def test_event_details_displays_complete_information_and_availability(self):
        response = self.client.get(reverse("event:event_details", args=[self.event.slug]))

        self.assertContains(response, self.event.title)
        self.assertContains(response, self.event.description)
        self.assertContains(response, self.event.local)
        self.assertContains(response, "4 horas")
        self.assertContains(response, "1 de 2 disponíveis")
        self.assertContains(response, "1 participante")
        self.assertContains(response, "Inscrições abertas")

    def test_finished_event_is_identified_as_closed(self):
        event = self.create_event(
            "Evento passado",
            organizer=self.organization,
            event_date=timezone.now() - timedelta(days=1),
        )

        response = self.client.get(reverse("event:event_details", args=[event.slug]))

        self.assertContains(response, "Encerrado")

    def test_event_not_found_returns_404(self):
        response = self.client.get(reverse("event:event_details", args=["nao-existe"]))

        self.assertEqual(response.status_code, 404)

    def test_event_details_allows_return_to_event_list(self):
        response = self.client.get(reverse("event:event_details", args=[self.event.slug]))

        self.assertContains(response, reverse("event:list_events"))

    def test_event_details_allows_organization_to_edit_and_delete(self):
        response = self.client.get(reverse("event:event_details", args=[self.event.slug]))

        self.assertContains(response, reverse("event:edit_event", args=[self.event.slug]))
        self.assertContains(response, reverse("event:delete_event", args=[self.event.slug]))

    def test_participant_cannot_be_added_twice_to_same_event(self):
        self.event.participants.add(self.volunteer)

        self.assertEqual(self.event.participants.filter(pk=self.volunteer.pk).count(), 1)


class EventSaveTests(EventTestCase):
    def setUp(self):
        self.organization = self.create_organization()
        self.client.force_login(self.organization.user)

    def test_create_event_screen_uses_expected_template_and_fields(self):
        response = self.client.get(reverse("event:create_event"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cadastro de evento")
        self.assertContains(response, "Título do evento")
        self.assertContains(response, 'type="datetime-local"')
        self.assertContains(response, "Salvar e sair")
        self.assertContains(response, "Salvar e continuar")

    def test_create_event_save_and_exit_redirects_to_my_events(self):
        response = self.client.post(
            reverse("event:create_event"),
            self.valid_event_form_data(self.organization),
        )

        self.assertRedirects(response, reverse("event:list_my_events"))

    def test_create_event_save_and_continue_redirects_to_create_screen(self):
        response = self.client.post(
            reverse("event:create_event"),
            self.valid_event_form_data(
                self.organization,
                title="Mutirao que continua",
                continue_editing="True",
            ),
        )

        self.assertRedirects(response, reverse("event:create_event"))

    def test_edit_event_screen_uses_expected_template_and_fields(self):
        event = self.create_event(organizer=self.organization)

        response = self.client.get(reverse("event:edit_event", args=[event.slug]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alteração de evento")
        self.assertContains(response, event.title)
        self.assertContains(response, 'type="datetime-local"')
        self.assertContains(response, "Horas")

    def test_edit_event_save_and_exit_redirects_to_details(self):
        event = self.create_event(organizer=self.organization)

        response = self.client.post(
            reverse("event:edit_event", args=[event.slug]),
            self.valid_event_form_data(self.organization, title="Evento alterado"),
        )

        event.refresh_from_db()
        self.assertEqual(event.title, "Evento alterado")
        self.assertRedirects(response, event.get_absolute_url())

    def test_edit_event_save_and_continue_redirects_to_edit_screen(self):
        event = self.create_event(organizer=self.organization)

        response = self.client.post(
            reverse("event:edit_event", args=[event.slug]),
            self.valid_event_form_data(
                self.organization,
                title="Evento segue editando",
                continue_editing="True",
            ),
        )

        event.refresh_from_db()
        self.assertRedirects(response, reverse("event:edit_event", args=[event.slug]))


class EventDeleteTests(EventTestCase):
    def setUp(self):
        self.organization = self.create_organization("dona", "11.222.333/0001-81")
        self.other_organization = self.create_organization("outra", "22.333.444/0001-55")
        self.event = self.create_event(organizer=self.organization)

    def test_delete_confirmation_without_participants_has_enabled_submit(self):
        self.client.force_login(self.organization.user)

        response = self.client.get(reverse("event:delete_event", args=[self.event.slug]))

        self.assertContains(response, "Exclusão de evento")
        self.assertContains(response, "Participantes")
        self.assertContains(response, ">0</dd>", html=False)
        self.assertNotContains(response, "confirmParticipantsDeletion")
        self.assertNotContains(response, "data-delete-button")

    def test_delete_confirmation_with_participants_requires_checkbox(self):
        volunteer = self.create_volunteer()
        self.event.participants.add(volunteer)
        self.client.force_login(self.organization.user)

        response = self.client.get(reverse("event:delete_event", args=[self.event.slug]))

        self.assertContains(response, "confirmParticipantsDeletion")
        self.assertContains(response, "data-delete-confirmation")
        self.assertContains(response, "data-delete-button")
        self.assertContains(response, "disabled")
        self.assertContains(response, "1 participante")

    def test_organizer_can_delete_event_from_confirmation(self):
        self.client.force_login(self.organization.user)

        response = self.client.post(
            reverse("event:delete_event", args=[self.event.slug]),
            {"_method": "DELETE"},
        )

        self.assertRedirects(response, reverse("core:home"))
        self.assertFalse(Event.objects.filter(pk=self.event.pk).exists())

    def test_non_organizer_cannot_delete_event(self):
        self.client.force_login(self.other_organization.user)

        response = self.client.post(
            reverse("event:delete_event", args=[self.event.slug]),
            {"_method": "DELETE"},
        )

        self.assertIn(response.status_code, [403, 404])
        self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())
