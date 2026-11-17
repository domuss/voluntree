"""EventForm validado diretamente, com banco de teste e relógio controlado."""

from django.test import TestCase, tag

from apps.core.tests import ScenarioMixin, case
from apps.organization.forms import CheckInForm, EventForm
from apps.organization.models import Event


@tag("unit")
class EventFormTests(ScenarioMixin, TestCase):
    def test_formulario_tem_os_campos_esperados_e_continue_editing_oculto(self):
        form = EventForm()
        self.assertEqual(list(form.fields), ['title', 'description', 'local', 'spots', 'event_date', 'duration', 'organizers', 'continue_editing', 'create_more', 'check_in_activated'])
        self.assertIn('continue_editing', [field.name for field in form.hidden_fields()])
        rendered_field = str(form['continue_editing'])
        self.assertIn('type="hidden"', rendered_field)
        self.assertIn('name="continue_editing"', rendered_field)
        self.assertIn('id="continue_editing"', rendered_field)

    def test_data_usa_seletor_visual_de_data_e_hora(self):
        self.assertEqual(EventForm().fields['event_date'].widget.input_type, 'datetime-local')

    def test_duracao_informa_que_e_em_horas(self):
        self.assertEqual(EventForm().fields['duration'].widget.attrs['placeholder'], 'Horas')

    @case("TC-S1-US32113-data-passada")
    def test_formulario_data_passada(self):
        before = Event.objects.count()
        form = EventForm(self.event_data(event_date="2030-05-13T09:00"))
        self.assertFalse(form.is_valid())
        self.assertIn("event_date", form.errors)
        self.assertEqual(Event.objects.count(), before)

    def test_dados_validos_sao_aceitos_sem_flags_de_navegacao(self):
        form = EventForm(self.event_data())
        self.assertTrue(form.is_valid(), form.errors)
        self.assertIs(form.cleaned_data["continue_editing"], False)
        self.assertIs(form.cleaned_data["create_more"], False)

    def test_campos_obrigatorios(self):
        form = EventForm({})
        self.assertFalse(form.is_valid())
        self.assertCountEqual(form.errors, ["title", "description", "local", "spots", "event_date", "duration"])

    def test_vagas_e_duracao_nao_aceitam_negativos(self):
        form = EventForm(self.event_data(spots=-1, duration=-2))
        self.assertFalse(form.is_valid())
        self.assertCountEqual(form.errors, ["spots", "duration"])

    def test_data_fora_do_formato_do_campo_e_recusada(self):
        form = EventForm(self.event_data(event_date="21/05/2030 09:00"))
        self.assertFalse(form.is_valid())
        self.assertIn("event_date", form.errors)

    def test_titulo_repetido_e_recusado(self):
        form = EventForm(self.event_data(title=self.event.title))
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_formulario_de_check_in_nao_tem_campos_editaveis(self):
        self.assertEqual(list(CheckInForm().fields), [])


def check_in_flag_test(variation, enabled):
    @case("SPEC-S2-US32622-CA32620", variation)
    def check(self):
        form = EventForm(self.event_data(check_in_activated=enabled))
        self.assertTrue(form.is_valid(), form.errors)
        event = form.save()
        event.refresh_from_db()
        self.assertIs(event.check_in_activated, enabled)
    return check


for variation, enabled in [("V01", True), ("V02", False)]:
    setattr(EventFormTests, f"test_credenciamento_flag_{variation}", check_in_flag_test(variation, enabled))
