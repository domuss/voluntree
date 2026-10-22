"""Testes funcionais HTTP de eventos e credenciamento, Sprints 1 e 2."""
from datetime import timedelta
import re
from urllib.parse import parse_qs, urlsplit

from django.core import mail
from django.db import IntegrityError, transaction
from django.test import Client, TestCase, tag, override_settings
from django.urls import NoReverseMatch, reverse
from django.utils import timezone

from apps.core.tests import ScenarioMixin, case
from apps.organization.forms import EventForm
from apps.organization.models import Event, Organization
from apps.user.models import User
from apps.volunteer.models import Subscription, Volunteer


@tag("functional")
class EventFunctionalTestCase(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.client = Client(raise_request_exception=False)
        self.client.force_login(self.casa)

    def detail(self, event=None):
        return reverse('event:event_details', args=[(event or self.event).slug])

    def request(self, route, *, event=None, method='get', data=None, **kwargs):
        return getattr(self.client, method)(reverse(route, args=[event.slug] if event else []), data or {}, **kwargs)

    def subscribe(self, user=None, event=None, **kwargs):
        return Subscription.objects.create(volunteer=(user or self.clara).volunteer, event=event or self.event, **kwargs)

    def events(self, response):
        self.assertEqual(response.status_code, 200)
        return list(response.context['object_list'])

    def event_ids(self, response):
        return [event.pk for event in self.events(response)]

    def replace_events(self, rows):
        Event.objects.all().delete()
        result = []
        for title, days, duration, spots in rows:
            event = Event.objects.create(title=title, description='Limpeza', local='Praça Central', event_date=self.clock.return_value + timedelta(days=days), duration=duration, spots=spots)
            event.organizers.add(self.org)
            result.append(event)
        return result

    def sort_data(self):
        return self.replace_events([('Alfa', 2, 4, 20), ('Bravo', 1, 6, 8), ('Charlie', 3, 2, 12)])

    def filter_data(self):
        return self.replace_events([('E1', 7, 2, 10), ('E2', 8, 4, 10), ('E3', -2, 6, 10)])

    def mutate_event(self, **values):
        for key, value in values.items():
            setattr(self.event, key, value)
        self.event.save()

    def csrf_client(self, user=None):
        client = Client(enforce_csrf_checks=True, raise_request_exception=False)
        if user:
            client.force_login(user)
        client.get(reverse('user:login'))
        token = client.cookies.get('csrftoken')
        if token is None:
            client.get(self.detail())
            token = client.cookies.get('csrftoken')
        self.assertIsNotNone(token)
        return (client, {'HTTP_X_CSRFTOKEN': token.value})


def list_open(self):
    now = self.clock.return_value
    future, ongoing, closed = self.replace_events([('Futuro', 1, 2, 10), ('Em andamento', 0, 2, 10), ('Encerrado', -1, 2, 10)])
    ongoing.event_date = now - timedelta(hours=1)
    ongoing.save()
    self.assertCountEqual(self.event_ids(self.request('event:list_events')), [future.pk, ongoing.pk])
    self.assertEqual(self.event_ids(self.request('event:list_events', data={'open': 'false'})), [closed.pk])


def list_basic(self, mine=False):
    response = self.request('event:list_my_events' if mine else 'event:list_events')
    self.assertEqual(response.status_code, 200)
    cards = re.findall('<article\\b.*?</article>', response.content.decode(), re.S)
    card = next((card for card in cards if self.event.title in card), '')
    for value in [self.event.title, self.event.local, self.casa.name, timezone.localtime(self.event.event_date).strftime('%d/%m/%Y')]:
        self.assertIn(value, card)


def list_link(self, mine=False):
    response = self.request('event:list_my_events' if mine else 'event:list_events')
    self.assertContains(response, self.detail())
    details = self.client.get(self.detail())
    self.assertEqual(details.context['object'].pk, self.event.pk)
    self.assertContains(details, self.event.description)


def list_empty(self, mine=False):
    if mine:
        self.event.organizers.clear()
    else:
        Event.objects.all().delete()
    response = self.request('event:list_my_events' if mine else 'event:list_events')
    self.assertEqual(self.events(response), [])
    self.assertContains(response, 'Nenhum evento')


def own_list(self):
    self.assertEqual(self.event_ids(self.request('event:list_my_events')), [self.event.pk])


def details_fields(self):
    response = self.client.get(self.detail())
    self.assertEqual(response.context['object'].pk, self.event.pk)
    for value in [self.event.title, self.event.description, self.event.local, timezone.localtime(self.event.event_date).strftime('%d/%m/%Y'), '09:00', '10 de 10 disponíveis']:
        self.assertContains(response, value)


def details_availability(self, variation):
    self.client.force_login(self.clara)
    if variation < 3:
        self.subscribe(self.clara)
        self.subscribe(self.joao)
        if variation == 2:
            self.mutate_event(spots=2)
    else:
        self.mutate_event(event_date=self.clock.return_value - timedelta(days=1))
    response = self.client.get(self.detail())
    if variation < 3:
        available = 8 if variation == 1 else 0
        self.assertEqual(response.context['available_spots'], available)
        self.assertContains(response, f'{available} de {self.event.spots} disponíveis')
        self.assertContains(response, 'Inscrições abertas' if variation == 1 else 'Sem vagas')
    else:
        self.assertContains(response, 'Encerrado')
        self.assertNotContains(response, 'action="' + reverse('volunteer:subscribe', args=[self.event.slug]) + '"')


def missing_details(self):
    response = self.client.get(reverse('event:event_details', args=['evento-inexistente']))
    self.assertEqual(response.status_code, 404)
    self.assertNotIn(self.event.description, response.content.decode())


def back_to_list(self):
    response = self.client.get(self.detail())
    self.assertContains(response, 'aria-label="Voltar para eventos"')
    self.assertContains(response, reverse('core:home'))
    final = self.client.get(reverse('core:home'), follow=True)
    self.assertEqual(final.status_code, 200)
    self.assertContains(final, self.detail())


def create_exit(self):
    response = self.request('event:create_event', method='post', data=self.event_data(title='Novo Mutirão'))
    created = Event.objects.get(title='Novo Mutirão')
    self.assertEqual(created.local, 'Praça Central')
    self.assertRedirects(response, reverse('event:list_my_events'))
    self.assertContains(self.request('event:list_my_events'), created.title)


def create_past(self):
    data = self.event_data(title='Inválido', event_date=(self.clock.return_value - timedelta(days=1)).strftime('%Y-%m-%dT%H:%M'))
    before = Event.objects.count()
    response = self.request('event:create_event', method='post', data=data)
    self.assertEqual(response.status_code, 200)
    self.assertIn('event_date', response.context['form'].errors)
    self.assertContains(response, response.context['form'].errors['event_date'][0])
    self.assertEqual(Event.objects.count(), before)


def edit_save(self, continuing):
    data = self.event_data(title=self.event.title, description='Limpeza ampliada', organizers=[self.org.pk], continue_editing=continuing)
    response = self.request('event:edit_event', event=self.event, method='post', data=data)
    self.event.refresh_from_db()
    expected = reverse('event:edit_event', args=[self.event.slug]) if continuing else self.detail()
    self.assertRedirects(response, expected)
    self.assertEqual(self.event.description, 'Limpeza ampliada')
    if continuing:
        data['description'] = 'Segunda alteração'
        self.request('event:edit_event', event=self.event, method='post', data=data)
        self.event.refresh_from_db()
        self.assertEqual(self.event.description, 'Segunda alteração')
        self.assertEqual(Event.objects.count(), 2)


def edit_link(self, list_page):
    response = self.request('event:list_my_events') if list_page else self.client.get(self.detail())
    edit = reverse('event:edit_event', args=[self.event.slug])
    self.assertContains(response, edit)
    response = self.client.get(edit)
    self.assertEqual(response.context['form'].instance.pk, self.event.pk)
    self.assertEqual(response.context['form'].initial['description'], self.event.description)


def delete_http(self, source='details'):
    url = reverse('event:delete_event', args=[self.event.slug])
    source_response = self.request('event:list_my_events') if source == 'list' else self.client.get(self.detail())
    self.assertContains(source_response, url)
    client, headers = self.csrf_client(self.casa)
    self.assertEqual(client.get(url).status_code, 200)
    self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())
    response = client.post(url, {'_method': 'DELETE', 'csrfmiddlewaretoken': headers['HTTP_X_CSRFTOKEN']}, **headers)
    self.assertEqual(response.status_code, 302)
    self.assertFalse(Event.objects.filter(pk=self.event.pk).exists())
    final = client.get(response.url, follow=True)
    self.assertEqual(final.status_code, 200)
    self.assertEqual(final.request['PATH_INFO'], reverse('event:list_events'))


def delete_counts(self, with_subscription):
    if with_subscription:
        self.subscribe()
    response = self.request('event:delete_event', event=self.event)
    self.assertEqual(response.status_code, 200)
    self.assertEqual(response.context['participants_count'], int(with_subscription))
    self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())


def delete_protected(self):
    subscription = self.subscribe()
    client, headers = self.csrf_client(self.casa)
    response = client.post(reverse('event:delete_event', args=[self.event.slug]), {'_method': 'DELETE', 'csrfmiddlewaretoken': headers['HTTP_X_CSRFTOKEN']}, **headers)
    self.assertEqual(response.status_code, 409)
    self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())
    self.assertTrue(Subscription.objects.filter(pk=subscription.pk).exists())
    self.assertRegex(response.content.decode().lower(), 'inscri|particip')


def sort_events(self, mine, index):
    items = self.sort_data()
    keys = ['title', 'title', 'event_date', 'event_date', 'duration', 'duration', 'spots', 'spots']
    expected = [(0, 1, 2), (2, 1, 0), (1, 0, 2), (2, 0, 1), (2, 0, 1), (1, 0, 2), (1, 2, 0), (0, 2, 1)][index]
    response = self.request('event:list_my_events' if mine else 'event:list_events', data={'order_by': keys[index], 'order': '-' if index % 2 else '', 'open': ''})
    self.assertEqual(self.event_ids(response), [items[i].pk for i in expected])


def filter_events(self, mine, index):
    items = self.filter_data()
    date = (self.clock.return_value + timedelta(days=7 if index != 5 else 30)).date().isoformat()
    params = [{'event_date_e': date}, {'duration_gte': 4}, {'duration_lte': 2}, {'open': 'true'}, {'open': 'false'}, {'event_date_e': date}][index]
    params = {'open': '', **params}
    expected = [(0,), (1, 2), (0,), (0, 1), (2,), ()][index]
    response = self.request('event:list_my_events' if mine else 'event:list_events', data=params)
    self.assertEqual(self.event_ids(response), [items[i].pk for i in expected])
    if not expected:
        self.assertContains(response, 'Nenhum evento')


def home(self):
    response = self.client.get(reverse('core:home'), follow=True)
    self.assertEqual(response.status_code, 200)
    self.assertIn((reverse('event:list_events'), 302), response.redirect_chain)
    self.assertContains(response, self.event.title)


def pagination(self, index):
    items = self.replace_events([(f'Página {i:02}', 7, 2, 10) for i in range(53)])
    starts = [1, 2, 1, 14, 1]
    targets = [2, 1, 14, 1, 7]
    query = {'q': 'Página', 'duration_gte': 2, 'order_by': 'title', 'order': '-', 'open': 'true'}
    first = self.request('event:list_events', data={**query, 'page': starts[index]})
    self.assertEqual(first.context['page_obj'].number, starts[index])
    html = first.content.decode()
    if index != 4:
        import html as html_module
        links = re.findall('href="([^"]+)"', html)
        matching = [parse_qs(urlsplit(html_module.unescape(link)).query) for link in links]
        self.assertTrue(any((all((q.get(k) == [str(value)] for k, value in {**query, 'page': targets[index]}.items())) for q in matching)))
    else:
        self.assertContains(first, 'name="page"')
    response = self.request('event:list_events', data={**query, 'page': targets[index]})
    page = response.context['page_obj']
    self.assertEqual(page.number, targets[index])
    self.assertEqual(page.paginator.num_pages, 14)
    expected = list(reversed(items))[(targets[index] - 1) * 4:targets[index] * 4]
    self.assertEqual(self.event_ids(response), [e.pk for e in expected])


def temporal_boundary(self, index):
    start = self.clock.return_value - timedelta(hours=1)
    self.mutate_event(event_date=start, duration=2)
    self.clock.return_value = start + timedelta(hours=2, seconds=[-1, 0, 1][index])
    expected_open = index == 0
    self.client.force_login(self.clara)
    response = self.request('event:list_events', data={'open': 'true'})
    self.assertEqual(self.event.pk in self.event_ids(response), expected_open)
    details = self.client.get(self.detail())
    self.assertEqual(details.context['event_has_finished'], not expected_open)
    self.assertContains(details, 'Inscrições abertas' if expected_open else 'Encerrado')
    self.client.force_login(self.casa)
    my = self.request('event:list_my_events', data={'open': 'true'})
    self.assertEqual(self.event.pk in self.event_ids(my), expected_open)


def invalid_params(self, index):
    items = self.sort_data()
    params = [{'event_date_e': 'nao-e-data'}, {'duration_gte': 'abc'}, {'duration_lte': '-1'}, {'order_by': 'desconhecido'}, {'order': 'xyz'}][index]
    before = list(Event.objects.values())
    response = self.request('event:list_events', data=params)
    self.assertEqual(response.status_code, 200 if index == 3 else 400)
    if index == 3:
        self.assertEqual(self.event_ids(response), [e.pk for e in items])
    self.assertEqual(list(Event.objects.values()), before)


def create_continue(self):
    data = self.event_data(title='Novo primeiro', create_more=True)
    response = self.request('event:create_event', method='post', data=data)
    self.assertRedirects(response, reverse('event:create_event'))
    form_response = self.request('event:create_event')
    self.assertFalse(form_response.context['form'].is_bound)
    self.assertFalse(form_response.context['form'].initial.get('title'))
    self.assertTrue(Event.objects.filter(title='Novo primeiro').exists())
    data['title'] = 'Novo segundo'
    self.request('event:create_event', method='post', data=data)
    self.assertEqual(Event.objects.filter(title__in=['Novo primeiro', 'Novo segundo']).count(), 2)


def create_auto(self):
    self.request('event:create_event', method='post', data=self.event_data(title='Novo automático', organizers=[]))
    event = Event.objects.get(title='Novo automático')
    self.assertEqual(set(event.organizers.values_list('pk', flat=True)), {self.org.pk})
    self.assertContains(self.request('event:list_my_events'), event.title)


def preserve_orgs(self, continuing):
    self.event.organizers.add(self.other_org)
    before = set(self.event.organizers.values_list('pk', flat=True))
    response = self.request('event:edit_event', event=self.event, method='post', data=self.event_data(title=self.event.title, description='Limpeza ampliada', organizers=[self.other_org.pk], continue_editing=continuing))
    self.assertEqual(response.status_code, 302)
    self.event.refresh_from_db()
    self.assertEqual(self.event.description, 'Limpeza ampliada')
    self.assertEqual(set(self.event.organizers.values_list('pk', flat=True)), before)
    self.assertEqual(Event.objects.count(), 2)


def org_selection(self, editing):
    if editing:
        self.event.organizers.add(self.other_org)
    response = self.request('event:edit_event', event=self.event) if editing else self.request('event:create_event')
    choices = list(response.context['form'].fields['organizers'].queryset.values_list('pk', flat=True))
    self.assertNotIn(self.org.pk, choices)
    self.assertIn(self.other_org.pk, choices)
    data = self.event_data(title=self.event.title if editing else 'Outra criação', organizers=[self.other_org.pk])
    response = self.request('event:edit_event', event=self.event, method='post', data=data) if editing else self.request('event:create_event', method='post', data=data)
    self.assertEqual(response.status_code, 302)
    event = Event.objects.get(title=data['title'])
    self.assertEqual(set(event.organizers.values_list('pk', flat=True)), {self.org.pk, self.other_org.pk})


def deletion_authorization(self, foreign):
    if not foreign:
        return delete_http(self)
    self.client.force_login(self.vizinha)
    url = reverse('event:delete_event', args=[self.event.slug])
    self.assertEqual(self.client.get(url).status_code, 404)
    self.assertEqual(self.client.post(url, {'_method': 'DELETE'}).status_code, 404)
    self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())


def foreign_edit(self, posting):
    before = Event.objects.filter(pk=self.other_event.pk).values().get()
    organizers = set(self.other_event.organizers.values_list('pk', flat=True))
    response = self.request('event:edit_event', event=self.other_event, method='post' if posting else 'get', data=self.event_data(title='Tomado', organizers=[self.org.pk]) if posting else None)
    self.assertEqual(response.status_code, 404)
    self.other_event.refresh_from_db()
    after = Event.objects.filter(pk=self.other_event.pk).values().get()
    self.assertEqual(before, after)
    self.assertEqual(set(self.other_event.organizers.values_list('pk', flat=True)), organizers)


def management_actions(self, index):
    self.client.force_login([self.casa, self.vizinha, self.clara, self.casa][index])
    response = self.request('event:list_my_events') if index == 3 else self.client.get(self.detail())
    for route in ['event:edit_event', 'event:delete_event']:
        url = reverse(route, args=[self.event.slug])
        if index in (0, 3):
            self.assertContains(response, url)
        else:
            self.assertNotContains(response, url)
    if index == 3:
        self.assertEqual(self.event_ids(response), [self.event.pk])


def volunteers(self, kind):
    if kind != 'empty':
        self.subscribe()
    if kind == 'isolation':
        self.subscribe(self.joao, self.other_event)
    response = self.request('event:event_volunteers', event=self.event)
    self.assertEqual(response.status_code, 200)
    if kind == 'empty':
        self.assertContains(response, 'Não existem voluntários vinculados')
        self.assertEqual(list(response.context['volunteers']), [])
    else:
        self.assertContains(response, self.clara.name)
        self.assertEqual([v.pk for v in response.context['volunteers']], [self.clara.volunteer.pk])
        if kind == 'isolation':
            self.assertNotContains(response, self.joao.name)


def organizers(self, kind):
    self.client.force_login(self.clara)
    if kind == 'empty':
        self.event.organizers.clear()
    response = self.client.get(self.detail())
    self.assertEqual(response.status_code, 200)
    values = list(response.context['object'].organizers.values_list('pk', flat=True))
    self.assertEqual(values, [] if kind == 'empty' else [self.org.pk])
    if kind == 'empty':
        self.assertContains(response, 'Nenhuma organização vinculada')
    else:
        self.assertContains(response, self.casa.name)
        self.assertNotContains(response, self.vizinha.name)


def search(self, index):
    items = self.replace_events([('Mutirão verde', 7, 2, 10), ('Ação social', 7, 2, 10), ('Visita', 7, 2, 10)])
    items[1].description = 'Projeto verde'
    items[1].save()
    items[2].description = 'Apoio'
    items[2].save()
    terms = ['Mutirão', 'Projeto', 'verde', 'inexistente-xyz']
    expected = [(0,), (1,), (1, 0), ()][index]
    response = self.request('event:list_events', data={'q': terms[index]})
    self.assertCountEqual(self.event_ids(response), [items[i].pk for i in expected])
    if not expected:
        self.assertContains(response, 'Nenhum evento')


def checkin_setup(self):
    self.mutate_event(check_in_activated=True)
    self.clock.return_value = self.event.event_date
    return self.subscribe()


def checkin(self):
    subscription = checkin_setup(self)
    url = reverse('event:check_in', args=[self.event.slug, self.clara.volunteer.pk])
    client, headers = self.csrf_client(self.casa)
    response = client.get(url)
    self.assertEqual(response.status_code, 200)
    self.assertContains(response, self.clara.name)
    subscription.refresh_from_db()
    self.assertFalse(subscription.showed_up)
    response = client.post(url, {}, **headers)
    self.assertRedirects(response, reverse('event:checked_in', args=[self.event.slug]))
    subscription.refresh_from_db()
    self.assertEqual(subscription.showed_up_at, self.clock.return_value)
    self.assertTrue(subscription.showed_up)
    listing = client.get(response.url)
    self.assertContains(listing, self.clara.name)
    self.assertContains(listing, 'Credenciado')


def optional_checkin(self, enabled):
    data = self.event_data(title='Configuração', check_in_activated=enabled)
    response = self.request('event:create_event', method='post', data=data)
    self.assertEqual(response.status_code, 302)
    event = Event.objects.get(title='Configuração')
    self.assertEqual(event.check_in_activated, enabled)
    form = self.request('event:edit_event', event=event).context['form']
    self.assertEqual(form.initial['check_in_activated'], enabled)


def own_presence(self, index):
    self.mutate_event(check_in_activated=True)
    self.subscribe(showed_up_at=self.clock.return_value if index == 2 else None)
    self.subscribe(self.joao, showed_up_at=self.clock.return_value if index == 1 else None)
    self.client.force_login(self.clara)
    for _ in range(2):
        response = self.client.get(self.detail())
        self.assertContains(response, 'Credenciado' if index == 2 else 'Não credenciado')


def checkin_window(self, index):
    subscription = checkin_setup(self)
    start = self.event.event_date
    self.clock.return_value = [start - timedelta(seconds=1), start, start + timedelta(hours=2, seconds=-1), start + timedelta(hours=2), start + timedelta(hours=2, seconds=1)][index]
    allowed = index in (1, 2)
    client, headers = self.csrf_client(self.casa)
    response = client.post(reverse('event:check_in', args=[self.event.slug, self.clara.volunteer.pk]), {}, **headers)
    self.assertEqual(response.status_code, 302 if allowed else 409)
    subscription.refresh_from_db()
    self.assertEqual(subscription.showed_up, allowed)
    self.assertEqual(subscription.showed_up_at, self.clock.return_value if allowed else None)


def repeated_checkin(self):
    subscription = checkin_setup(self)
    first = self.clock.return_value
    subscription.showed_up_at = first
    subscription.save()
    self.clock.return_value += timedelta(minutes=1)
    url = reverse('event:check_in', args=[self.event.slug, self.clara.volunteer.pk])
    response = self.client.get(url, follow=True)
    self.assertContains(response, 'já credenciado')
    client, headers = self.csrf_client(self.casa)
    self.assertEqual(client.post(url, {}, **headers).status_code, 302)
    subscription.refresh_from_db()
    self.assertEqual(subscription.showed_up_at, first)
    self.assertEqual(Subscription.objects.filter(event=self.event, volunteer=self.clara.volunteer).count(), 1)


def checkin_authorization(self, index):
    sub = checkin_setup(self)
    if index == 3:
        self.mutate_event(check_in_activated=False)
    actor = self.vizinha if index == 0 else self.clara if index == 1 else self.casa
    target = self.joao if index == 2 else self.clara
    self.client.force_login(actor)
    url = reverse('event:check_in', args=[self.event.slug, target.volunteer.pk])
    expected = 403 if index == 1 else 404
    self.assertEqual(self.client.get(url).status_code, expected)
    self.assertEqual(self.client.post(url).status_code, expected)
    sub.refresh_from_db()
    self.assertIsNone(sub.showed_up_at)
    if index in (0, 1, 3):
        self.assertEqual(self.client.get(reverse('event:checked_in', args=[self.event.slug])).status_code, expected)


class ConsultaEventoTests(EventFunctionalTestCase):
    @case('SPEC-S1-US31124-CA31606', variation='V01')
    def test_mostrar_disponibilidade_com_vagas(self):
        details_availability(self, 1)

    @case('SPEC-S1-US31124-CA31606', variation='V02')
    def test_mostrar_disponibilidade_sem_vagas(self):
        details_availability(self, 2)

    @case('SPEC-S1-US31124-CA31606', variation='V03')
    def test_mostrar_disponibilidade_encerrado(self):
        details_availability(self, 3)

    @case('TC-S1-US31124-CA31604', variation='unica')
    def test_mostrar_informacoes_completas(self):
        details_fields(self)

    @case('TC-S1-US31124-CA31607', variation='unica')
    def test_retornar_404_para_evento_inexistente(self):
        missing_details(self)

    @case('TC-S1-US31124-CA31608', variation='unica')
    def test_voltar_para_listagem(self):
        back_to_list(self)



class ExclusaoEventoTests(EventFunctionalTestCase):
    @case('SPEC-S1-US31241-CA31199', variation='V01')
    def test_informar_total_de_inscritos_sem_inscritos(self):
        delete_counts(self, False)

    @case('SPEC-S1-US31241-CA31199', variation='V02')
    def test_informar_total_de_inscritos_com_inscritos(self):
        delete_counts(self, True)

    @case('SPEC-S2-US32227-CA31197', variation='V01')
    def test_autorizar_exclusao_para_organizadora(self):
        deletion_authorization(self, False)

    @case('SPEC-S2-US32227-CA31197', variation='V02')
    def test_autorizar_exclusao_negar_para_outra_organizacao(self):
        deletion_authorization(self, True)

    @case('TC-S1-US31241-CA31198', variation='unica')
    def test_abrir_confirmacao_sem_remover_e_confirmar_exclusao(self):
        delete_http(self)

    @case('TC-S1-US31241-CA31239', variation='unica')
    def test_excluir_a_partir_de_meus_eventos(self):
        delete_http(self, 'list')

    @case('TC-S1-US31241-CA31240', variation='unica')
    def test_excluir_a_partir_dos_detalhes(self):
        delete_http(self)

    @case('TC-S1-US31241-bloqueio-inscritos', variation='unica')
    def test_retornar_409_e_preservar_evento_com_inscritos(self):
        delete_protected(self)



class EdicaoEventoTests(EventFunctionalTestCase):
    @case('SPEC-S2-BUG33362-edicao-alheia', variation='V01')
    def test_recusar_edicao_de_evento_alheio_get(self):
        foreign_edit(self, False)

    @case('SPEC-S2-BUG33362-edicao-alheia', variation='V02')
    def test_recusar_edicao_de_evento_alheio_post(self):
        foreign_edit(self, True)

    @case('SPEC-S2-BUG33364-acoes-por-organizador', variation='V01')
    def test_mostrar_acoes_apenas_para_organizadora_detalhes_proprios(self):
        management_actions(self, 0)

    @case('SPEC-S2-BUG33364-acoes-por-organizador', variation='V02')
    def test_mostrar_acoes_apenas_para_organizadora_outra_organizacao(self):
        management_actions(self, 1)

    @case('SPEC-S2-BUG33364-acoes-por-organizador', variation='V03')
    def test_mostrar_acoes_apenas_para_organizadora_voluntario(self):
        management_actions(self, 2)

    @case('SPEC-S2-BUG33364-acoes-por-organizador', variation='V04')
    def test_mostrar_acoes_apenas_para_organizadora_meus_eventos(self):
        management_actions(self, 3)

    @case('SPEC-S2-BUG33365-preservar-organizadores', variation='V01')
    def test_preservar_organizacoes_ao_editar_descricao_salvar_e_sair(self):
        preserve_orgs(self, False)

    @case('SPEC-S2-BUG33365-preservar-organizadores', variation='V02')
    def test_preservar_organizacoes_ao_editar_descricao_continuar_editando(self):
        preserve_orgs(self, True)

    @case('TC-S1-US31135-CA31204', variation='unica')
    def test_salvar_e_sair_para_detalhes(self):
        edit_save(self, False)

    @case('TC-S1-US31135-CA31205', variation='unica')
    def test_salvar_e_continuar_editando(self):
        edit_save(self, True)

    @case('TC-S1-US31243-CA31244', variation='unica')
    def test_abrir_formulario_por_meus_eventos(self):
        edit_link(self, True)

    @case('TC-S1-US31247-CA31245', variation='unica')
    def test_abrir_formulario_pelos_detalhes(self):
        edit_link(self, False)



class CredenciamentoTests(EventFunctionalTestCase):
    @case('SPEC-S2-BUG33378-presenca-nos-detalhes', variation='V01')
    def test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_sem_presenca(self):
        own_presence(self, 0)

    @case('SPEC-S2-BUG33378-presenca-nos-detalhes', variation='V02')
    def test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_somente_outro_credenciado(self):
        own_presence(self, 1)

    @case('SPEC-S2-BUG33378-presenca-nos-detalhes', variation='V03')
    def test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_com_presenca_propria(self):
        own_presence(self, 2)

    @case('SPEC-S2-US32622-autorizacao-credenciamento', variation='V01')
    def test_recusar_credenciamento_outra_organizacao(self):
        checkin_authorization(self, 0)

    @case('SPEC-S2-US32622-autorizacao-credenciamento', variation='V02')
    def test_recusar_credenciamento_voluntario(self):
        checkin_authorization(self, 1)

    @case('SPEC-S2-US32622-autorizacao-credenciamento', variation='V03')
    def test_recusar_credenciamento_alvo_sem_inscricao(self):
        checkin_authorization(self, 2)

    @case('SPEC-S2-US32622-autorizacao-credenciamento', variation='V04')
    def test_recusar_credenciamento_credenciamento_desativado(self):
        checkin_authorization(self, 3)

    @case('SPEC-S2-US32622-janela-credenciamento', variation='V01')
    def test_validar_janela_temporal_antes_do_inicio(self):
        checkin_window(self, 0)

    @case('SPEC-S2-US32622-janela-credenciamento', variation='V02')
    def test_validar_janela_temporal_no_inicio(self):
        checkin_window(self, 1)

    @case('SPEC-S2-US32622-janela-credenciamento', variation='V03')
    def test_validar_janela_temporal_antes_do_termino(self):
        checkin_window(self, 2)

    @case('SPEC-S2-US32622-janela-credenciamento', variation='V04')
    def test_validar_janela_temporal_no_termino(self):
        checkin_window(self, 3)

    @case('SPEC-S2-US32622-janela-credenciamento', variation='V05')
    def test_validar_janela_temporal_apos_termino(self):
        checkin_window(self, 4)

    @case('TC-S2-US32622-CA32619', variation='unica')
    def test_confirmar_presenca_e_mostrar_na_lista(self):
        checkin(self)

    @case('TC-S2-US32622-repeticao-credenciamento', variation='unica')
    def test_preservar_primeiro_instante_ao_repetir_confirmacao(self):
        repeated_checkin(self)

    @case('TC-S2-US32680-CA32621', variation='unica')
    def test_mostrar_presenca_persistida_na_inscricao(self):
        checkin(self)



class ListagemEventosTests(EventFunctionalTestCase):
    @case('SPEC-S2-MEL33367-paginacao', variation='V01')
    def test_paginar_preservando_busca_filtros_e_ordenacao_proxima(self):
        pagination(self, 0)

    @case('SPEC-S2-MEL33367-paginacao', variation='V02')
    def test_paginar_preservando_busca_filtros_e_ordenacao_anterior(self):
        pagination(self, 1)

    @case('SPEC-S2-MEL33367-paginacao', variation='V03')
    def test_paginar_preservando_busca_filtros_e_ordenacao_ultima(self):
        pagination(self, 2)

    @case('SPEC-S2-MEL33367-paginacao', variation='V04')
    def test_paginar_preservando_busca_filtros_e_ordenacao_primeira(self):
        pagination(self, 3)

    @case('SPEC-S2-MEL33367-paginacao', variation='V05')
    def test_paginar_preservando_busca_filtros_e_ordenacao_salto(self):
        pagination(self, 4)

    @case('SPEC-S2-US31126-CA32221', variation='V01')
    def test_ordenar_titulo_crescente(self):
        sort_events(self, False, 0)

    @case('SPEC-S2-US31126-CA32221', variation='V02')
    def test_ordenar_titulo_decrescente(self):
        sort_events(self, False, 1)

    @case('SPEC-S2-US31126-CA32221', variation='V03')
    def test_ordenar_data_crescente(self):
        sort_events(self, False, 2)

    @case('SPEC-S2-US31126-CA32221', variation='V04')
    def test_ordenar_data_decrescente(self):
        sort_events(self, False, 3)

    @case('SPEC-S2-US31126-CA32221', variation='V05')
    def test_ordenar_duracao_crescente(self):
        sort_events(self, False, 4)

    @case('SPEC-S2-US31126-CA32221', variation='V06')
    def test_ordenar_duracao_decrescente(self):
        sort_events(self, False, 5)

    @case('SPEC-S2-US31126-CA32221', variation='V07')
    def test_ordenar_vagas_crescente(self):
        sort_events(self, False, 6)

    @case('SPEC-S2-US31126-CA32221', variation='V08')
    def test_ordenar_vagas_decrescente(self):
        sort_events(self, False, 7)

    @case('SPEC-S2-US31126-CA32223', variation='V01')
    def test_filtrar_data_exata(self):
        filter_events(self, False, 0)

    @case('SPEC-S2-US31126-CA32223', variation='V02')
    def test_filtrar_duracao_minima(self):
        filter_events(self, False, 1)

    @case('SPEC-S2-US31126-CA32223', variation='V03')
    def test_filtrar_duracao_maxima(self):
        filter_events(self, False, 2)

    @case('SPEC-S2-US31126-CA32223', variation='V04')
    def test_filtrar_abertos(self):
        filter_events(self, False, 3)

    @case('SPEC-S2-US31126-CA32223', variation='V05')
    def test_filtrar_encerrados(self):
        filter_events(self, False, 4)

    @case('SPEC-S2-US31126-CA32223', variation='V06')
    def test_filtrar_sem_resultados(self):
        filter_events(self, False, 5)

    @case('SPEC-S2-US31126-fronteira-temporal', variation='V01')
    def test_classificar_estado_temporal_um_segundo_antes_do_termino(self):
        temporal_boundary(self, 0)

    @case('SPEC-S2-US31126-fronteira-temporal', variation='V02')
    def test_classificar_estado_temporal_no_instante_do_termino(self):
        temporal_boundary(self, 1)

    @case('SPEC-S2-US31126-fronteira-temporal', variation='V03')
    def test_classificar_estado_temporal_um_segundo_apos_termino(self):
        temporal_boundary(self, 2)

    @case('SPEC-S2-US31126-parametros-invalidos', variation='V01')
    def test_tratar_parametro_data_invalida(self):
        invalid_params(self, 0)

    @case('SPEC-S2-US31126-parametros-invalidos', variation='V02')
    def test_tratar_parametro_duracao_nao_inteira(self):
        invalid_params(self, 1)

    @case('SPEC-S2-US31126-parametros-invalidos', variation='V03')
    def test_tratar_parametro_duracao_negativa(self):
        invalid_params(self, 2)

    @case('SPEC-S2-US31126-parametros-invalidos', variation='V04')
    def test_tratar_parametro_ordenacao_desconhecida_usa_titulo(self):
        invalid_params(self, 3)

    @case('SPEC-S2-US31126-parametros-invalidos', variation='V05')
    def test_tratar_parametro_operador_invalido(self):
        invalid_params(self, 4)

    @case('TC-S1-US31125-CA31563', variation='unica')
    def test_listar_somente_futuros_e_em_andamento(self):
        list_open(self)

    @case('TC-S1-US31125-CA31564', variation='unica')
    def test_mostrar_nome_data_local_e_organizacao(self):
        list_basic(self, False)

    @case('TC-S1-US31125-CA31565', variation='unica')
    def test_abrir_detalhes_do_evento_listado(self):
        list_link(self, False)

    @case('TC-S1-US31125-CA31566', variation='unica')
    def test_informar_listagem_vazia(self):
        list_empty(self, False)

    @case('TC-S2-MEL33366-home-eventos', variation='unica')
    def test_redirecionar_home_para_eventos(self):
        home(self)



class CadastroEventoTests(EventFunctionalTestCase):
    @case('SPEC-S2-MEL33376-organizacao-na-selecao', variation='V01')
    def test_omitir_organizacao_atual_e_preservar_vinculo_na_criacao(self):
        org_selection(self, False)

    @case('SPEC-S2-MEL33376-organizacao-na-selecao', variation='V02')
    def test_omitir_organizacao_atual_e_preservar_vinculo_na_edicao(self):
        org_selection(self, True)

    @case('SPEC-S2-US32622-CA32620', variation='V01')
    def test_permitir_credenciamento_opcional_ativado(self):
        optional_checkin(self, True)

    @case('SPEC-S2-US32622-CA32620', variation='V02')
    def test_permitir_credenciamento_opcional_desativado(self):
        optional_checkin(self, False)

    @case('TC-S1-US32113-CA32130', variation='unica')
    def test_salvar_e_sair_para_meus_eventos(self):
        create_exit(self)

    @case('TC-S1-US32113-data-passada', variation='unica')
    def test_recusar_data_passada_sem_persistir(self):
        create_past(self)

    @case('TC-S2-US32210-CA32129', variation='unica')
    def test_salvar_e_continuar_criando_com_formulario_vazio(self):
        create_continue(self)

    @case('TC-S2-US32210-CA32211', variation='unica')
    def test_associar_automaticamente_organizacao_criadora(self):
        create_auto(self)



class MeusEventosTests(EventFunctionalTestCase):
    @case('SPEC-S2-US32155-CA32220', variation='V01')
    def test_ordenar_titulo_crescente(self):
        sort_events(self, True, 0)

    @case('SPEC-S2-US32155-CA32220', variation='V02')
    def test_ordenar_titulo_decrescente(self):
        sort_events(self, True, 1)

    @case('SPEC-S2-US32155-CA32220', variation='V03')
    def test_ordenar_data_crescente(self):
        sort_events(self, True, 2)

    @case('SPEC-S2-US32155-CA32220', variation='V04')
    def test_ordenar_data_decrescente(self):
        sort_events(self, True, 3)

    @case('SPEC-S2-US32155-CA32220', variation='V05')
    def test_ordenar_duracao_crescente(self):
        sort_events(self, True, 4)

    @case('SPEC-S2-US32155-CA32220', variation='V06')
    def test_ordenar_duracao_decrescente(self):
        sort_events(self, True, 5)

    @case('SPEC-S2-US32155-CA32220', variation='V07')
    def test_ordenar_vagas_crescente(self):
        sort_events(self, True, 6)

    @case('SPEC-S2-US32155-CA32220', variation='V08')
    def test_ordenar_vagas_decrescente(self):
        sort_events(self, True, 7)

    @case('SPEC-S2-US32155-CA32222', variation='V01')
    def test_filtrar_data_exata(self):
        filter_events(self, True, 0)

    @case('SPEC-S2-US32155-CA32222', variation='V02')
    def test_filtrar_duracao_minima(self):
        filter_events(self, True, 1)

    @case('SPEC-S2-US32155-CA32222', variation='V03')
    def test_filtrar_duracao_maxima(self):
        filter_events(self, True, 2)

    @case('SPEC-S2-US32155-CA32222', variation='V04')
    def test_filtrar_abertos(self):
        filter_events(self, True, 3)

    @case('SPEC-S2-US32155-CA32222', variation='V05')
    def test_filtrar_encerrados(self):
        filter_events(self, True, 4)

    @case('SPEC-S2-US32155-CA32222', variation='V06')
    def test_filtrar_sem_resultados(self):
        filter_events(self, True, 5)

    @case('TC-S1-US31133-CA32216', variation='unica')
    def test_isolar_eventos_da_organizacao_autenticada(self):
        own_list(self)

    @case('TC-S1-US31133-CA32217', variation='unica')
    def test_mostrar_nome_data_local_e_organizacao(self):
        list_basic(self, True)

    @case('TC-S1-US31133-CA32218', variation='unica')
    def test_abrir_detalhes_do_evento_proprio(self):
        list_link(self, True)

    @case('TC-S1-US31133-CA32219', variation='unica')
    def test_informar_listagem_vazia(self):
        list_empty(self, True)



class BuscaEventosTests(EventFunctionalTestCase):
    @case('SPEC-S2-US32225-CA32673', variation='V01')
    def test_buscar_no_titulo_ou_na_descricao_titulo(self):
        search(self, 0)

    @case('SPEC-S2-US32225-CA32673', variation='V02')
    def test_buscar_no_titulo_ou_na_descricao_descricao(self):
        search(self, 1)

    @case('SPEC-S2-US32225-CA32673', variation='V03')
    def test_buscar_no_titulo_ou_na_descricao_termo_em_ambos(self):
        search(self, 2)

    @case('SPEC-S2-US32225-CA32673', variation='V04')
    def test_buscar_no_titulo_ou_na_descricao_termo_sem_resultado(self):
        search(self, 3)

    @case('TC-S2-US32225-CA32672', variation='unica')
    def test_buscar_titulo_pelo_campo_de_busca(self):
        search(self, 0)



class VoluntariosEventoTests(EventFunctionalTestCase):
    @case('TC-S2-US31094-CA32487', variation='unica')
    def test_identificar_inscrito_pelo_nome(self):
        volunteers(self, 'name')

    @case('TC-S2-US31094-CA32489', variation='unica')
    def test_informar_evento_sem_voluntarios(self):
        volunteers(self, 'empty')

    @case('TC-S2-US31094-isolamento-voluntarios', variation='unica')
    def test_isolar_inscritos_pelo_evento(self):
        volunteers(self, 'isolation')



class OrganizadorasEventoTests(EventFunctionalTestCase):
    @case('TC-S2-US31098-CA32494', variation='unica')
    def test_identificar_organizacao_pelo_nome(self):
        organizers(self, 'name')

    @case('TC-S2-US31098-CA32496', variation='unica')
    def test_informar_evento_sem_organizadoras(self):
        organizers(self, 'empty')

    @case('TC-S2-US31098-isolamento-organizacoes', variation='unica')
    def test_isolar_organizadoras_pelo_evento(self):
        organizers(self, 'isolation')



# Testes anteriores preservados e atualizados para o contrato das specs.

@tag('functional')
@override_settings(PASSWORD_HASHERS=['django.contrib.auth.hashers.MD5PasswordHasher'])
class EventTestCase(TestCase):

    def create_user(self, username, email, name):
        return User.objects.create_user(username=username, email=email, name=name, password='senha-forte-123')

    def create_organization(self, username='ong', cnpj='11.222.333/0001-81'):
        user = self.create_user(username, f'{username}@example.com', f'ONG {username}')
        return Organization.objects.create(user=user, cnpj=cnpj)

    def create_volunteer(self, username='voluntario', cpf='529.982.247-25'):
        user = self.create_user(username, f'{username}@example.com', f'Voluntario {username}')
        return Volunteer.objects.create(user=user, cpf=cpf)

    def create_event(self, title='Mutirao', organizer=None, event_date=None, **kwargs):
        organizer = organizer or self.create_organization()
        event = Event.objects.create(title=title, description=kwargs.get('description', f'Descricao de {title}'), local=kwargs.get('local', 'Rua das Flores, 123'), spots=kwargs.get('spots', 10), duration=kwargs.get('duration', 4), event_date=event_date or timezone.now() + timedelta(days=7))
        event.organizers.add(organizer)
        return event

    def valid_event_form_data(self, organizer, title='Mutirao solidario', **overrides):
        data = {'title': title, 'description': 'Descricao completa do evento', 'local': 'Rua das Flores, 123', 'spots': '12', 'event_date': (timezone.now() + timedelta(days=10)).strftime('%Y-%m-%dT%H:%M'), 'duration': '3', 'organizers': [str(organizer.pk)], 'continue_editing': '', 'create_more': '', 'check_in_activated': ''}
        data.update(overrides)
        return data


class EventFormTestsLegado(EventTestCase):

    def test_event_form_contains_expected_fields_and_hidden_continue_editing(self):
        form = EventForm()
        self.assertEqual(list(form.fields), ['title', 'description', 'local', 'spots', 'event_date', 'duration', 'organizers', 'continue_editing', 'create_more', 'check_in_activated'])
        self.assertIn('continue_editing', [field.name for field in form.hidden_fields()])
        rendered_field = str(form['continue_editing'])
        self.assertIn('type="hidden"', rendered_field)
        self.assertIn('name="continue_editing"', rendered_field)
        self.assertIn('id="continue_editing"', rendered_field)

    def test_event_date_uses_visual_datetime_picker(self):
        form = EventForm()
        self.assertEqual(form.fields['event_date'].widget.input_type, 'datetime-local')

    def test_duration_field_informs_hours(self):
        form = EventForm()
        self.assertEqual(form.fields['duration'].widget.attrs['placeholder'], 'Horas')

    def test_past_event_date_is_invalid(self):
        organizer = self.create_organization()
        form = EventForm(data=self.valid_event_form_data(organizer, event_date=(timezone.now() - timedelta(days=1)).strftime('%Y-%m-%dT%H:%M')))
        self.assertFalse(form.is_valid())
        self.assertIn('event_date', form.errors)


class EventListTestsLegado(EventTestCase):

    def setUp(self):
        self.organization = self.create_organization('principal', '11.222.333/0001-81')
        self.other_organization = self.create_organization('outra', '22.333.444/0001-55')
        self.active_event = self.create_event('Evento ativo', organizer=self.organization)
        self.other_event = self.create_event('Evento de outra ONG', organizer=self.other_organization)
        self.finished_event = self.create_event('Evento encerrado', organizer=self.organization, event_date=timezone.now() - timedelta(days=2))

    def test_event_list_requires_login(self):
        response = self.client.get(reverse('event:list_events'))
        self.assertRedirects(response, f"{reverse('user:login')}?next={reverse('event:list_events')}")

    def test_event_list_displays_active_events_with_basic_information(self):
        self.client.force_login(self.organization.user)
        response = self.client.get(reverse('event:list_events'))
        self.assertContains(response, 'Evento ativo')
        self.assertContains(response, 'Rua das Flores, 123')
        self.assertContains(response, '4h')
        self.assertContains(response, 'Aberto')
        self.assertNotContains(response, 'Evento encerrado')

    def test_event_list_allows_access_to_details(self):
        self.client.force_login(self.organization.user)
        response = self.client.get(reverse('event:list_events'))
        self.assertContains(response, self.active_event.get_absolute_url())
        self.assertContains(response, f'aria-label="Ver detalhes de {self.active_event.title}"')

    def test_event_list_does_not_show_management_actions(self):
        self.client.force_login(self.organization.user)
        response = self.client.get(reverse('event:list_events'))
        self.assertNotContains(response, reverse('event:edit_event', args=[self.active_event.slug]))
        self.assertNotContains(response, reverse('event:delete_event', args=[self.active_event.slug]))

    def test_my_events_lists_only_events_from_authenticated_organization(self):
        self.client.force_login(self.organization.user)
        response = self.client.get(reverse('event:list_my_events'))
        self.assertContains(response, 'Evento ativo')
        self.assertContains(response, 'Evento encerrado')
        self.assertNotContains(response, 'Evento de outra ONG')

    def test_my_events_shows_create_edit_and_delete_actions(self):
        self.client.force_login(self.organization.user)
        response = self.client.get(reverse('event:list_my_events'))
        self.assertContains(response, reverse('event:create_event'))
        self.assertContains(response, reverse('event:edit_event', args=[self.active_event.slug]))
        self.assertContains(response, reverse('event:delete_event', args=[self.active_event.slug]))

    def test_empty_my_events_informs_user_and_offers_create_action(self):
        empty_organization = self.create_organization('vazia', '33.444.555/0001-99')
        self.client.force_login(empty_organization.user)
        response = self.client.get(reverse('event:list_my_events'))
        self.assertContains(response, 'Nenhum evento cadastrado')
        self.assertContains(response, reverse('event:create_event'))


class EventDetailsTestsLegado(EventTestCase):

    def setUp(self):
        self.organization = self.create_organization()
        self.event = self.create_event(spots=2, organizer=self.organization)
        self.volunteer = self.create_volunteer()
        Subscription.objects.create(event=self.event, volunteer=self.volunteer)
        self.client.force_login(self.organization.user)

    def test_event_details_displays_complete_information_and_availability(self):
        response = self.client.get(reverse('event:event_details', args=[self.event.slug]))
        self.assertContains(response, self.event.title)
        self.assertContains(response, self.event.description)
        self.assertContains(response, self.event.local)
        self.assertContains(response, '4 horas')
        self.assertContains(response, '1 de 2 disponíveis')
        self.assertContains(response, '1 participante')
        self.assertContains(response, 'Inscrições abertas')

    def test_finished_event_is_identified_as_closed(self):
        event = self.create_event('Evento passado', organizer=self.organization, event_date=timezone.now() - timedelta(days=1))
        response = self.client.get(reverse('event:event_details', args=[event.slug]))
        self.assertContains(response, 'Encerrado')

    def test_event_not_found_returns_404(self):
        response = self.client.get(reverse('event:event_details', args=['nao-existe']))
        self.assertEqual(response.status_code, 404)

    def test_event_details_allows_return_to_event_list(self):
        response = self.client.get(reverse('event:event_details', args=[self.event.slug]))
        self.assertContains(response, reverse('event:list_events'))

    def test_event_details_allows_organization_to_edit_and_delete(self):
        response = self.client.get(reverse('event:event_details', args=[self.event.slug]))
        self.assertContains(response, reverse('event:edit_event', args=[self.event.slug]))
        self.assertContains(response, reverse('event:delete_event', args=[self.event.slug]))


class EventSaveTestsLegado(EventTestCase):

    def setUp(self):
        self.organization = self.create_organization()
        self.client.force_login(self.organization.user)

    def test_create_event_screen_uses_expected_template_and_fields(self):
        response = self.client.get(reverse('event:create_event'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Cadastro de evento')
        self.assertContains(response, 'Título do evento')
        self.assertContains(response, 'type="datetime-local"')
        self.assertContains(response, 'Salvar e sair')
        self.assertContains(response, 'Salvar e continuar')

    def test_create_event_save_and_exit_redirects_to_my_events(self):
        response = self.client.post(reverse('event:create_event'), self.valid_event_form_data(self.organization))
        self.assertRedirects(response, reverse('event:list_my_events'))

    def test_create_event_save_and_continue_redirects_to_create_screen(self):
        response = self.client.post(reverse('event:create_event'), self.valid_event_form_data(self.organization, title='Mutirao que continua', create_more='True', continue_editing='False'))
        self.assertRedirects(response, reverse('event:create_event'))

    def test_edit_event_screen_uses_expected_template_and_fields(self):
        event = self.create_event(organizer=self.organization)
        response = self.client.get(reverse('event:edit_event', args=[event.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Alteração de evento')
        self.assertContains(response, event.title)
        self.assertContains(response, 'type="datetime-local"')
        self.assertContains(response, 'Horas')

    def test_edit_event_save_and_exit_redirects_to_details(self):
        event = self.create_event(organizer=self.organization)
        response = self.client.post(reverse('event:edit_event', args=[event.slug]), self.valid_event_form_data(self.organization, title='Evento alterado'))
        event.refresh_from_db()
        self.assertEqual(event.title, 'Evento alterado')
        self.assertRedirects(response, event.get_absolute_url())

    def test_edit_event_save_and_continue_redirects_to_edit_screen(self):
        event = self.create_event(organizer=self.organization)
        response = self.client.post(reverse('event:edit_event', args=[event.slug]), self.valid_event_form_data(self.organization, title='Evento segue editando', continue_editing='True'))
        event.refresh_from_db()
        self.assertRedirects(response, reverse('event:edit_event', args=[event.slug]))


class EventDeleteTestsLegado(EventTestCase):

    def setUp(self):
        self.organization = self.create_organization('dona', '11.222.333/0001-81')
        self.other_organization = self.create_organization('outra', '22.333.444/0001-55')
        self.event = self.create_event(organizer=self.organization)

    def test_delete_confirmation_without_participants_has_enabled_submit(self):
        self.client.force_login(self.organization.user)
        response = self.client.get(reverse('event:delete_event', args=[self.event.slug]))
        self.assertContains(response, 'Exclusão de evento')
        self.assertContains(response, 'Participantes')
        self.assertContains(response, '>0</dd>', html=False)
        self.assertNotContains(response, 'confirmParticipantsDeletion')
        self.assertNotContains(response, 'data-delete-button')

    def test_delete_confirmation_with_participants_keeps_delete_blocked(self):
        volunteer = self.create_volunteer()
        Subscription.objects.create(event=self.event, volunteer=volunteer)
        self.client.force_login(self.organization.user)
        response = self.client.get(reverse('event:delete_event', args=[self.event.slug]))
        self.assertNotContains(response, 'confirmParticipantsDeletion')
        self.assertNotContains(response, 'data-delete-confirmation')
        self.assertContains(response, 'data-delete-button')
        self.assertContains(response, 'disabled')
        self.assertContains(response, '1 participante')

    def test_organizer_can_delete_event_from_confirmation(self):
        self.client.force_login(self.organization.user)
        response = self.client.post(reverse('event:delete_event', args=[self.event.slug]), {'_method': 'DELETE'})
        self.assertRedirects(response, reverse('core:home'), fetch_redirect_response=False)
        listing = self.client.get(response.url, follow=True)
        self.assertEqual(listing.status_code, 200)
        self.assertEqual(listing.request['PATH_INFO'], reverse('event:list_events'))
        self.assertFalse(Event.objects.filter(pk=self.event.pk).exists())

    def test_non_organizer_cannot_delete_event(self):
        self.client.force_login(self.other_organization.user)
        response = self.client.post(reverse('event:delete_event', args=[self.event.slug]), {'_method': 'DELETE'})
        self.assertIn(response.status_code, [403, 404])
        self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())


from django.db import transaction
from django.db.models.deletion import ProtectedError


@tag("functional")
class EventPersistenciaTests(ScenarioMixin, TestCase):
    """Formulários completos e relações persistidas no banco de testes."""

    @case("TC-S1-US32113-data-passada")
    def test_formulario_data_passada(self):
        before = Event.objects.count()
        form = EventForm(self.event_data(event_date="2030-05-13T09:00"))
        self.assertFalse(form.is_valid())
        self.assertIn("event_date", form.errors)
        self.assertEqual(Event.objects.count(), before)

    @case("TC-S1-US31241-bloqueio-inscritos")
    def test_protecao_evento_inscrito(self):
        subscription = Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        with self.assertRaises(ProtectedError), transaction.atomic():
            self.event.delete()
        self.assertTrue(Event.objects.filter(pk=self.event.pk).exists())
        self.assertTrue(Subscription.objects.filter(pk=subscription.pk).exists())


def availability_test(variation, spots, expected):
    @case("SPEC-S1-US31124-CA31606", variation)
    def check(self):
        self.event.spots = spots
        self.event.save()
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.event)
        self.assertEqual(self.event.remaining_spots, expected)
        self.assertEqual(self.other_event.remaining_spots, 10)
    return check


for variation, spots, expected in [("V01", 10, 8), ("V02", 2, 0)]:
    setattr(EventPersistenciaTests, f"test_disponibilidade_{variation}", availability_test(variation, spots, expected))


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
    setattr(EventPersistenciaTests, f"test_credenciamento_flag_{variation}", check_in_flag_test(variation, enabled))
