"""Regras de evento com relógio e consulta ao banco isolados."""

from datetime import timedelta
from unittest.mock import PropertyMock, patch

from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, tag

from apps.core.tests import T0
from apps.organization.forms import EventForm
from apps.organization.models import Event
from apps.volunteer.models import Subscription


@tag("unit")
class EventUnitTests(SimpleTestCase):
    def test_is_active_considera_data_vagas_e_cancelamento(self):
        for event_date, remaining, canceled, expected in (
            (T0 + timedelta(seconds=1), 1, False, True),
            (T0, 1, False, False),
            (T0 - timedelta(seconds=1), 1, False, False),
            (None, 1, False, False),
            (T0 + timedelta(days=1), 0, False, False),
            (T0 + timedelta(days=1), -1, False, False),
            (T0 + timedelta(days=1), 1, True, False),
        ):
            with self.subTest(event_date=event_date, remaining=remaining, canceled=canceled):
                event = Event(event_date=event_date, canceled=canceled)
                with patch("django.utils.timezone.now", return_value=T0), patch.object(
                    Event, "remaining_spots", new_callable=PropertyMock, return_value=remaining
                ):
                    self.assertIs(event.is_active, expected)

    def test_validacao_da_data_recusa_o_instante_atual(self):
        form = EventForm()
        form.cleaned_data = {"event_date": T0}
        with patch("django.utils.timezone.now", return_value=T0):
            with self.assertRaisesMessage(ValidationError, "futuro"):
                form.clean_event_date()

    def test_vagas_restantes_descontam_inscricoes_do_evento(self):
        """SPEC-S1-US31124-CA31606 / V01: 10 vagas e 2 inscrições = 8."""
        event = Event(pk=73, spots=10)
        with patch.object(Subscription.objects, "filter", autospec=True) as query:
            query.return_value.count.return_value = 2
            self.assertEqual(event.remaining_spots, 8)
        query.assert_called_once_with(event=event)

    def test_evento_lotado_nao_tem_vagas_restantes(self):
        """SPEC-S1-US31124-CA31606 / V02: 2 vagas e 2 inscrições = 0."""
        event = Event(pk=74, spots=2)
        with patch.object(Subscription.objects, "filter", autospec=True) as query:
            query.return_value.count.return_value = 2
            self.assertEqual(event.remaining_spots, 0)
        query.assert_called_once_with(event=event)

    def test_validacao_da_data_recusa_passado(self):
        """TC-S1-US32113-data-passada: executar somente a regra do campo."""
        form = EventForm()
        form.cleaned_data = {"event_date": T0 - timedelta(seconds=1)}
        with patch("django.utils.timezone.now", return_value=T0):
            with self.assertRaisesMessage(ValidationError, "futuro"):
                form.clean_event_date()

    def test_validacao_da_data_aceita_futuro(self):
        form = EventForm()
        future = T0 + timedelta(days=1)
        form.cleaned_data = {"event_date": future}
        with patch("django.utils.timezone.now", return_value=T0):
            self.assertEqual(form.clean_event_date(), future)
