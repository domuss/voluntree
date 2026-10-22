"""Testes funcionais HTTP de inscrições e QRCode, Sprints 1 e 2."""
from datetime import timedelta

from django.core import mail
from django.db import IntegrityError, transaction
from django.test import Client, TestCase, tag
from django.urls import NoReverseMatch, reverse
from django.utils import timezone

from apps.core.tests import ScenarioMixin, case
from apps.organization.models import Event
from apps.volunteer.models import Subscription


@tag("functional")
class VolunteerFunctionalTestCase(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.client = Client(raise_request_exception=False)
        self.client.force_login(self.clara)

    def detail(self, event=None):
        return reverse('event:event_details', args=[(event or self.event).slug])

    def request(self, route, *, event=None, method='get', data=None, **kwargs):
        return getattr(self.client, method)(reverse(route, args=[event.slug] if event else []), data or {}, **kwargs)

    def subscribe(self, user=None, event=None, **kwargs):
        return Subscription.objects.create(volunteer=(user or self.clara).volunteer, event=event or self.event, **kwargs)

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

    def replace_no_delete(self, title):
        event = Event.objects.create(title=title, description='Apoio', local='Praça Central', event_date=self.clock.return_value + timedelta(days=7), duration=2, spots=10)
        event.organizers.add(self.org)
        return event


def subscribe_valid(self):
    self.client.force_login(self.clara)
    response = self.request('volunteer:subscribe', event=self.event, method='post')
    self.assertRedirects(response, self.detail())
    self.assertEqual(Subscription.objects.filter(event=self.event, volunteer=self.clara.volunteer).count(), 1)
    details = self.client.get(self.detail())
    self.assertTrue(details.context['is_subscribe'])
    self.assertContains(details, 'Cancelar inscrição')


def subscribe_duplicate(self):
    self.subscribe()
    self.client.force_login(self.clara)
    response = self.request('volunteer:subscribe', event=self.event, method='post', follow=True)
    self.assertEqual(response.status_code, 200)
    self.assertEqual(Subscription.objects.filter(event=self.event, volunteer=self.clara.volunteer).count(), 1)
    self.assertRegex(response.content.decode(), 'já est[áa].*(?:inscrito|escrito)')


def subscribe_unavailable(self, closed):
    self.client.force_login(self.clara)
    if closed:
        self.mutate_event(event_date=self.clock.return_value - timedelta(days=1))
    else:
        self.mutate_event(spots=1)
        self.subscribe(self.joao)
    response = self.request('volunteer:subscribe', event=self.event, method='post')
    self.assertEqual(response.status_code, 409 if closed else 302)
    self.assertFalse(Subscription.objects.filter(event=self.event, volunteer=self.clara.volunteer).exists())
    if not closed:
        self.assertRedirects(response, self.detail(), fetch_redirect_response=False)
        self.assertContains(self.client.get(self.detail()), 'Não há mais vagas')


def cancel(self):
    own = self.subscribe()
    other = self.subscribe(self.joao)
    self.client.force_login(self.clara)
    listing = self.request('volunteer:mySubscriptions')
    self.assertContains(listing, reverse('volunteer:unsubscribe', args=[self.event.slug]))
    self.assertTrue(Subscription.objects.filter(pk=own.pk).exists())
    before = self.event.remaining_spots
    client, headers = self.csrf_client(self.clara)
    response = client.post(reverse('volunteer:unsubscribe', args=[self.event.slug]), {}, **headers)
    self.assertRedirects(response, reverse('volunteer:mySubscriptions'), fetch_redirect_response=False)
    self.assertFalse(Subscription.objects.filter(pk=own.pk).exists())
    self.assertTrue(Subscription.objects.filter(pk=other.pk).exists())
    listing = client.get(reverse('volunteer:mySubscriptions'))
    self.assertNotContains(listing, self.event.title)
    self.assertContains(listing, 'Desinscrição realizada com sucesso!')
    self.assertEqual(self.event.remaining_spots, before + 1)


def subscription_list(self, empty):
    self.client.force_login(self.clara)
    if not empty:
        self.subscribe()
        self.subscribe(event=self.other_event)
        other = self.replace_no_delete('Visita')
        self.subscribe(self.joao, other)
    response = self.request('volunteer:mySubscriptions')
    self.assertEqual(response.status_code, 200)
    if empty:
        self.assertContains(response, 'Nenhuma inscrição ainda')
        self.assertEqual(list(response.context['MySubscriptions']), [])
    else:
        self.assertEqual({s.event_id for s in response.context['MySubscriptions']}, {self.event.pk, self.other_event.pk})
        for event in (self.event, self.other_event):
            self.assertContains(response, event.title)
            self.assertContains(response, event.local)
            self.assertContains(response, event.get_absolute_url())
            self.assertContains(response, timezone.localtime(event.event_date).strftime('%d/%m/%Y'))
        self.assertNotContains(response, 'Visita')


def qrcode_route(self):
    try:
        return reverse('volunteer:qrcode_generate', args=[self.event.slug])
    except NoReverseMatch:
        self.fail('Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio).')


def qrcode(self, email=False):
    self.mutate_event(check_in_activated=True)
    self.subscribe()
    self.client.force_login(self.clara)
    generate = qrcode_route(self)
    client, headers = self.csrf_client(self.clara)
    response = client.post(generate, {}, **headers)
    self.assertIn(response.status_code, (200, 302))
    page = client.get(reverse('volunteer:qrcode', args=[self.event.slug]))
    expected = reverse('event:check_in', args=[self.event.slug, self.clara.volunteer.pk])
    self.assertContains(page, expected)
    if email:
        self.assertEqual(len(mail.outbox), 1)
        message = mail.outbox[0]
        self.assertEqual(message.to, [self.clara.email])
        png = [a for a in message.attachments if getattr(a, 'mimetype', a[2] if isinstance(a, tuple) else None) == 'image/png']
        self.assertEqual(len(png), 1)
        content = png[0].content if hasattr(png[0], 'content') else png[0][1]
        # HTTP verifica transporte e conteúdo do e-mail; decodificação visual
        # do QRCode e execução de JavaScript ficam fora desta camada.
        self.assertTrue(content.startswith(b'\x89PNG\r\n\x1a\n'))
        self.assertIn(expected, message.body)
        client.get(reverse('volunteer:qrcode', args=[self.event.slug]))
        self.assertEqual(len(mail.outbox), 1)
        client.post(generate, {}, **headers)
        self.assertEqual(len(mail.outbox), 2)


def qr_authorization(self, index):
    self.mutate_event(check_in_activated=index != 3)
    sub = self.subscribe()
    self.client.logout()
    actor = [None, self.casa, self.joao, self.clara, self.clara][index]
    if actor:
        self.client.force_login(actor)
    slug = 'inexistente' if index == 4 else self.event.slug
    expected = [302, 403, 404, 404, 404][index]
    query = reverse('volunteer:qrcode', args=[slug])
    response = self.client.get(query)
    self.assertEqual(response.status_code, expected)
    if expected == 302:
        self.assertIn(reverse('user:login'), response.url)
    generate = qrcode_route(self)
    if index == 4:
        generate = generate.replace(self.event.slug, slug)
    response = self.client.post(generate)
    self.assertEqual(response.status_code, expected)
    sub.refresh_from_db()
    self.assertIsNone(sub.showed_up_at)
    self.assertEqual(len(getattr(mail, 'outbox', [])), 0)


def csrf_and_methods(self, route):
    """Complemento técnico: negativa CSRF com controle positivo da mesma rota."""
    self.subscribe()
    client, headers = self.csrf_client(self.clara)
    url = reverse(route, args=[self.event.slug])
    self.assertEqual(client.get(url).status_code, 405)
    self.assertEqual(client.post(url).status_code, 403)
    self.assertTrue(Subscription.objects.filter(event=self.event, volunteer=self.clara.volunteer).exists())
    self.assertEqual(client.post(url, {}, **headers).status_code, 302)


class InscricaoTests(VolunteerFunctionalTestCase):
    @case('SPEC-S1-US31127-evento-indisponivel', variation='V01')
    def test_recusar_inscricao_em_evento_encerrado(self):
        subscribe_unavailable(self, True)

    @case('SPEC-S1-US31127-evento-indisponivel', variation='V02')
    def test_recusar_inscricao_em_evento_lotado(self):
        subscribe_unavailable(self, False)

    @case('TC-S1-US31127-duplicidade', variation='unica')
    def test_impedir_inscricao_duplicada(self):
        subscribe_duplicate(self)

    @case('TC-S1-US31127-inscricao', variation='unica')
    def test_inscrever_voluntario_em_evento_com_vagas(self):
        subscribe_valid(self)

    @case('TC-S2-SEG-inscricao-csrf-metodo', variation='unica')
    def test_exigir_post_e_csrf_com_controle_positivo(self):
        csrf_and_methods(self, 'volunteer:subscribe')

    def test_evento_inexistente_retorna_404_sem_criar_inscricao(self):
        before = Subscription.objects.count()
        response = self.client.post(reverse('volunteer:subscribe', args=['inexistente']))
        self.assertEqual(response.status_code, 404)
        self.assertEqual(Subscription.objects.count(), before)

    def test_anonimo_nao_consegue_inscrever(self):
        self.client.logout()
        response = self.request('volunteer:subscribe', event=self.event, method='post')
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('user:login'), response.url)
        self.assertFalse(Subscription.objects.exists())

    def test_organizacao_nao_consegue_inscrever(self):
        self.client.force_login(self.casa)
        response = self.request('volunteer:subscribe', event=self.event, method='post')
        self.assertEqual(response.status_code, 403)
        self.assertFalse(Subscription.objects.exists())

    def test_payload_nao_pode_escolher_outro_voluntario(self):
        response = self.request(
            'volunteer:subscribe', event=self.event, method='post',
            data={'volunteer_id': self.joao.volunteer.pk, 'user_id': self.joao.pk},
        )
        self.assertRedirects(response, self.detail())
        self.assertEqual(
            list(Subscription.objects.values_list('volunteer_id', flat=True)),
            [self.clara.volunteer.pk],
        )



class QRCodeTests(VolunteerFunctionalTestCase):
    def test_consulta_e_recarga_mostram_destino_proprio_sem_enviar_email(self):
        self.mutate_event(check_in_activated=True)
        self.subscribe()
        url = reverse('volunteer:qrcode', args=[self.event.slug])
        expected = reverse('event:check_in', args=[self.event.slug, self.clara.volunteer.pk])
        for _ in range(2):
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, expected)
            self.assertContains(response, self.clara.name)
            self.assertEqual(len(getattr(mail, 'outbox', [])), 0)

    @case('SPEC-S2-US32680-autorizacao-qrcode', variation='V01')
    def test_recusar_consulta_e_geracao_anonimo(self):
        qr_authorization(self, 0)

    @case('SPEC-S2-US32680-autorizacao-qrcode', variation='V02')
    def test_recusar_consulta_e_geracao_organizacao(self):
        qr_authorization(self, 1)

    @case('SPEC-S2-US32680-autorizacao-qrcode', variation='V03')
    def test_recusar_consulta_e_geracao_voluntario_sem_inscricao(self):
        qr_authorization(self, 2)

    @case('SPEC-S2-US32680-autorizacao-qrcode', variation='V04')
    def test_recusar_consulta_e_geracao_credenciamento_desativado(self):
        qr_authorization(self, 3)

    @case('SPEC-S2-US32680-autorizacao-qrcode', variation='V05')
    def test_recusar_consulta_e_geracao_evento_inexistente(self):
        qr_authorization(self, 4)

    @case('TC-S2-US32680-CA32618', variation='unica')
    def test_gerar_codigo_da_inscricao_correta(self):
        qrcode(self)

    @case('TC-S2-US32680-email', variation='unica')
    def test_enviar_png_ao_proprio_email_uma_vez_por_acao(self):
        qrcode(self, True)



class CancelamentoTests(VolunteerFunctionalTestCase):
    @case('TC-S2-SEG-cancelamento-csrf-metodo', variation='unica')
    def test_exigir_post_e_csrf_com_controle_positivo(self):
        csrf_and_methods(self, 'volunteer:unsubscribe')

    @case('TC-S2-US31128-cancelamento', variation='unica')
    def test_cancelar_apenas_inscricao_propria_e_voltar_para_listagem(self):
        cancel(self)

    def test_usuario_sem_inscricao_nao_pode_cancelar_vinculo_de_outro(self):
        foreign = self.subscribe(self.joao)
        response = self.request(
            'volunteer:unsubscribe', event=self.event, method='post',
            data={'volunteer_id': self.joao.volunteer.pk, 'user_id': self.joao.pk},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Você não está inscrito neste evento.')
        self.assertTrue(Subscription.objects.filter(pk=foreign.pk).exists())
        self.assertEqual(Subscription.objects.count(), 1)

    def test_id_de_inscricao_forjado_nao_remove_inscricao_alheia(self):
        own = self.subscribe()
        foreign = self.subscribe(self.joao)
        response = self.request(
            'volunteer:unsubscribe', event=self.event, method='post',
            data={
                'subscription_id': foreign.pk,
                'volunteer_id': self.joao.volunteer.pk,
                'user_id': self.joao.pk,
            },
        )
        self.assertRedirects(response, reverse('volunteer:mySubscriptions'))
        self.assertFalse(Subscription.objects.filter(pk=own.pk).exists())
        self.assertTrue(Subscription.objects.filter(pk=foreign.pk).exists())

    def test_evento_inexistente_retorna_404_e_preserva_inscricoes(self):
        own = self.subscribe()
        foreign = self.subscribe(self.joao)
        response = self.client.post(reverse('volunteer:unsubscribe', args=['inexistente']))
        self.assertEqual(response.status_code, 404)
        self.assertCountEqual(
            Subscription.objects.values_list('pk', flat=True), [own.pk, foreign.pk],
        )

    def test_nao_inscrito_recebe_aviso_e_volta_para_listagem(self):
        response = self.request(
            'volunteer:unsubscribe', event=self.event, method='post', follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.request['PATH_INFO'], reverse('volunteer:mySubscriptions'))
        self.assertContains(response, 'Você não está inscrito neste evento.')
        self.assertFalse(Subscription.objects.exists())

    def test_repetir_cancelamento_nao_remove_outros_vinculos(self):
        own = self.subscribe()
        foreign = self.subscribe(self.joao)
        url = reverse('volunteer:unsubscribe', args=[self.event.slug])
        self.assertEqual(self.client.post(url).status_code, 302)
        response = self.client.post(url, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Você não está inscrito neste evento.')
        self.assertFalse(Subscription.objects.filter(pk=own.pk).exists())
        self.assertTrue(Subscription.objects.filter(pk=foreign.pk).exists())

    def test_anonimo_nao_consegue_cancelar_inscricao(self):
        own = self.subscribe()
        self.client.logout()
        response = self.request('volunteer:unsubscribe', event=self.event, method='post')
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('user:login'), response.url)
        self.assertTrue(Subscription.objects.filter(pk=own.pk).exists())

    def test_organizacao_nao_consegue_cancelar_inscricao(self):
        own = self.subscribe()
        self.client.force_login(self.casa)
        response = self.request('volunteer:unsubscribe', event=self.event, method='post')
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Subscription.objects.filter(pk=own.pk).exists())



class ListagemInscricoesTests(VolunteerFunctionalTestCase):
    @case('TC-S2-US31129-lista-vazia', variation='unica')
    def test_informar_ausencia_de_inscricoes(self):
        subscription_list(self, True)

    @case('TC-S2-US31129-listagem', variation='unica')
    def test_listar_apenas_inscricoes_do_usuario_autenticado(self):
        subscription_list(self, False)

    def test_parametros_forjados_nao_expoem_inscricoes_de_outro_usuario(self):
        own = self.subscribe()
        self.subscribe(self.joao, self.other_event)
        response = self.request(
            'volunteer:mySubscriptions',
            data={'user_id': self.joao.pk, 'volunteer_id': self.joao.volunteer.pk},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual([s.pk for s in response.context['MySubscriptions']], [own.pk])
        self.assertNotContains(response, self.other_event.title)

    def test_paginar_dez_inscricoes_por_pagina_sem_expor_outro_usuario(self):
        for index in range(11):
            event = self.replace_no_delete(f'Inscrição {index:02}')
            self.subscribe(event=event)
        self.subscribe(self.joao, self.other_event)
        first = self.request('volunteer:mySubscriptions')
        second = self.request('volunteer:mySubscriptions', data={'page': 2})
        self.assertEqual(first.status_code, 200)
        self.assertEqual(second.status_code, 200)
        first_ids = {s.pk for s in first.context['MySubscriptions']}
        second_ids = {s.pk for s in second.context['MySubscriptions']}
        self.assertEqual(len(first_ids), 10)
        self.assertEqual(len(second_ids), 1)
        self.assertFalse(first_ids & second_ids)
        self.assertEqual(first_ids | second_ids, set(
            Subscription.objects.filter(volunteer=self.clara.volunteer).values_list('pk', flat=True),
        ))
        self.assertNotContains(first, self.other_event.title)
        self.assertNotContains(second, self.other_event.title)

    def test_anonimo_precisa_autenticar_para_ver_inscricoes(self):
        self.subscribe()
        self.client.logout()
        url = reverse('volunteer:mySubscriptions')
        response = self.client.get(url)
        self.assertRedirects(response, f'{reverse("user:login")}?next={url}')


class SubscriptionPersistenceTests(VolunteerFunctionalTestCase):
    def test_volunteer_subscribe_event(self):
        """Preserva o teste original com fixtures e nomes dos campos válidos."""
        subscription = Subscription.objects.create(
            volunteer=self.clara.volunteer, event=self.event,
        )
        persisted = Subscription.objects.get(pk=subscription.pk)
        self.assertEqual(persisted.event, self.event)
        self.assertEqual(persisted.volunteer, self.clara.volunteer)

    def test_banco_impede_duplicidade_de_voluntario_no_mesmo_evento(self):
        """Migração da antiga relação Event.participants para Subscription."""
        first = self.subscribe()
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Subscription.objects.create(volunteer=self.clara.volunteer, event=self.event)
        self.assertEqual(
            list(Subscription.objects.filter(event=self.event).values_list('pk', flat=True)),
            [first.pk],
        )
