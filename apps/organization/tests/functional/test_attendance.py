"""US 34668: acompanhamento de presença via URLs, middleware e templates reais."""

from html.parser import HTMLParser
from urllib.parse import parse_qs, urlsplit

from django.test import TestCase, tag
from django.urls import reverse

from apps.core.tests import ScenarioMixin, T0
from apps.organization.models import Event
from apps.volunteer.models import Subscription, Volunteer


class AttendanceHTML(HTMLParser):
    def __init__(self, response):
        super().__init__()
        self.links = []
        self.inputs = []
        self.options = []
        self.forms = []
        self.current_form = None
        self.current_select = None
        self.feed(response.content.decode())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        elif tag == "input":
            self.inputs.append(attrs)
            if self.current_form is not None:
                self.current_form["inputs"].append(attrs)
        elif tag == "form":
            self.current_form = {**attrs, "inputs": []}
            self.forms.append(self.current_form)
        elif tag == "select":
            self.current_select = attrs.get("name")
        elif tag == "option" and self.current_select == "attendance":
            self.options.append(attrs)

    def handle_endtag(self, tag):
        if tag == "form":
            self.current_form = None
        elif tag == "select":
            self.current_select = None


@tag("functional")
class EventAttendanceTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.event.check_in_activated = True
        self.event.save()
        self.url = reverse("event:event_attendance", args=[self.event.slug])
        self.checked = Subscription.objects.create(
            event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0
        )
        self.pending = Subscription.objects.create(
            event=self.event, volunteer=self.joao.volunteer
        )
        self.client.force_login(self.casa)

    def assert_totals(self, response, registered=2, checked_in=1, not_checked_in=1):
        self.assertEqual(response.context["totals"], {
            "registered": registered,
            "checked_in": checked_in,
            "not_checked_in": not_checked_in,
        })

    def add_participants(self, count, checked_in):
        subscriptions = []
        for index in range(count):
            user = self.make_user(f"participante{checked_in}{index}", name="Mesmo nome")
            volunteer = Volunteer.objects.create(user=user, cpf=f"{index + 100 * checked_in:011d}")
            subscriptions.append(Subscription.objects.create(
                event=self.event, volunteer=volunteer,
                showed_up_at=T0 if checked_in else None,
            ))
        return subscriptions

    def test_responsavel_acessa_pelo_evento_e_consulta_situacoes(self):
        details = self.client.get(self.event.get_absolute_url())
        self.assertContains(details, f'href="{self.url}"')
        self.assertContains(details, "Acompanhamento de presença")
        response = self.client.get(self.url)
        self.assertContains(response, self.event.title)
        self.assertContains(response, "Credenciado")
        self.assertContains(response, "Não credenciado")
        self.assertContains(response, self.clara.name)
        self.assertContains(response, self.joao.name)
        self.assertContains(response, f'href="{self.event.get_absolute_url()}"')
        self.assertContains(response, self.clara.email)
        self.assertNotContains(response, self.clara.volunteer.cpf)
        self.assertEqual(list(response.context["subscriptions"]), [self.checked, self.pending])
        self.assert_totals(response)
        self.assertTrue(self.event.check_in_activated)

    def test_outra_organizacao_nao_acessa_url_direta_nem_alterando_evento(self):
        self.client.force_login(self.vizinha)
        self.assertNotContains(self.client.get(self.event.get_absolute_url()), self.url)
        for params in ({}, {"attendance": "checked_in"}, {"page": 2}):
            response = self.client.get(self.url, params)
            self.assertEqual(response.status_code, 404)
            self.assertNotIn("totals", response.context)
            self.assertNotIn("subscriptions", response.context)
        self.client.force_login(self.casa)
        other_url = reverse("event:event_attendance", args=[self.other_event.slug])
        self.assertEqual(self.client.get(other_url).status_code, 404)
        missing_url = reverse("event:event_attendance", args=["inexistente"])
        self.assertEqual(self.client.get(missing_url).status_code, 404)

    def test_anonimo_vai_ao_login_e_perfis_sem_organizacao_recebem_403(self):
        self.client.logout()
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(parse_qs(urlsplit(response.url).query)["next"], [self.url])
        self.assertEqual(urlsplit(response.url).path, reverse("user:login"))
        for user in (self.clara, self.sem_perfil, self.admin):
            with self.subTest(user=user.username):
                self.client.force_login(user)
                self.assertEqual(self.client.get(self.url).status_code, 403)
                self.assertNotContains(self.client.get(self.event.get_absolute_url()), self.url)

    def test_coorganizadora_acessa_sem_duplicar_participantes_ou_totais(self):
        self.event.organizers.add(self.other_org)
        for user in (self.casa, self.vizinha):
            self.client.force_login(user)
            response = self.client.get(self.url)
            self.assertEqual(response.context["paginator"].count, 2)
            self.assertEqual(list(response.context["subscriptions"]), [self.checked, self.pending])
            self.assert_totals(response)

    def test_inscricoes_e_credenciamentos_de_outros_eventos_nao_interferem(self):
        Subscription.objects.create(
            event=self.other_event, volunteer=self.clara.volunteer
        )
        Subscription.objects.create(
            event=self.other_event, volunteer=self.joao.volunteer, showed_up_at=T0
        )
        user = self.make_user("exclusivo", name="Exclusivo do outro evento")
        volunteer = Volunteer.objects.create(user=user, cpf="12345678901")
        Subscription.objects.create(event=self.other_event, volunteer=volunteer, showed_up_at=T0)
        response = self.client.get(self.url)
        self.assertNotContains(response, user.name)
        self.assert_totals(response)
        for attendance, expected in (("checked_in", self.checked), ("not_checked_in", self.pending)):
            response = self.client.get(self.url, {"attendance": attendance})
            self.assertEqual(list(response.context["subscriptions"]), [expected])
            self.assertEqual(response.context["paginator"].count, 1)
            self.assert_totals(response)
            selected = [o["value"] for o in AttendanceHTML(response).options if "selected" in o]
            self.assertEqual(selected, [attendance])

    def test_cancelamento_existente_remove_inscricao_da_lista_e_dos_totais(self):
        self.client.force_login(self.joao)
        self.client.post(reverse("volunteer:unsubscribe", args=[self.event.slug]))
        self.client.force_login(self.casa)
        response = self.client.get(self.url)
        self.assertEqual(list(response.context["subscriptions"]), [self.checked])
        self.assert_totals(response, registered=1, checked_in=1, not_checked_in=0)

    def test_credenciamento_existente_atualiza_situacao_e_indicadores(self):
        self.event.check_in_activated = True
        self.event.save()
        check_in_url = reverse("event:check_in", args=[self.event.slug, self.joao.volunteer.pk])
        confirmation = self.client.get(check_in_url)
        self.assertContains(confirmation, f'href="{self.url}"')
        self.assertRedirects(self.client.post(check_in_url), self.url)
        self.assertRedirects(self.client.get(check_in_url), self.url)
        response = self.client.get(self.url, {"attendance": "checked_in"})
        self.assertEqual(response.context["paginator"].count, 2)
        self.assert_totals(response, registered=2, checked_in=2, not_checked_in=0)

    def test_filtros_antes_da_paginacao_preservam_selecao_parametros_e_totais(self):
        self.add_participants(10, True)
        self.add_participants(10, False)
        for checked_in, attendance in ((True, "checked_in"), (False, "not_checked_in")):
            with self.subTest(attendance=attendance):
                params = {"attendance": attendance, "source": ["details", "management"]}
                first = self.client.get(self.url, params)
                self.assertEqual(len(first.context["subscriptions"]), 8)
                self.assertEqual(first.context["paginator"].count, 11)
                self.assert_totals(first, 22, 11, 11)
                page_links = [link for link in AttendanceHTML(first).links if "page=2" in link]
                self.assertTrue(page_links)
                for link in page_links:
                    self.assertEqual(parse_qs(urlsplit(link).query), {**params, "attendance": [attendance], "page": ["2"]})
                second = self.client.get(self.url + page_links[0])
                self.assertEqual(len(second.context["subscriptions"]), 3)
                self.assertEqual(second.context["totals"], first.context["totals"])
                selected = [o["value"] for o in AttendanceHTML(second).options if "selected" in o]
                self.assertEqual(selected, [attendance])
                # O formulário de filtro preserva outros parâmetros e omite page.
                forms = AttendanceHTML(second).forms
                inputs = next(f["inputs"] for f in forms if f.get("aria-label") == "Filtro de credenciamento")
                self.assertFalse(any(i.get("name") == "page" for i in inputs))
                self.assertEqual([i["value"] for i in inputs if i.get("name") == "source"], params["source"])
                jump_inputs = next(f["inputs"] for f in forms if f.get("aria-label") == "Selecionar página")
                self.assertEqual([i["value"] for i in jump_inputs if i.get("name") == "attendance"], [attendance])
                self.assertEqual([i["value"] for i in jump_inputs if i.get("name") == "source"], params["source"])
                changed = self.client.get(self.url, {"attendance": "all", "source": params["source"]})
                self.assertEqual(changed.context["page_obj"].number, 1)
                all_ids = [s.pk for response in (first, second) for s in response.context["subscriptions"]]
                self.assertEqual(len(set(all_ids)), 11)
                # Nomes iguais mantêm a ordem pela chave primária entre páginas.
                expected = list(Subscription.objects.filter(event=self.event, showed_up_at__isnull=not checked_in).order_by("volunteer__user__name", "pk").values_list("pk", flat=True))
                self.assertEqual(all_ids, expected)

    def test_evento_vazio_e_filtro_sem_resultados_sao_distintos_com_filtro_disponivel(self):
        self.pending.showed_up_at = T0
        self.pending.save()
        response = self.client.get(self.url, {"attendance": "not_checked_in"})
        self.assertContains(response, "Nenhum participante para este filtro")
        self.assertNotContains(response, "Nenhum inscrito neste evento")
        self.assertEqual(response.context["paginator"].count, 0)
        self.assert_totals(response, 2, 2, 0)
        empty = Event.objects.create(title="Evento sem inscritos", event_date=T0, local="Praça", description="Teste", spots=10, duration=1, check_in_activated=True)
        empty.organizers.add(self.org)
        empty_url = reverse("event:event_attendance", args=[empty.slug])
        for attendance in ("all", "checked_in", "not_checked_in"):
            empty_response = self.client.get(empty_url, {"attendance": attendance})
            self.assertContains(empty_response, "Nenhum inscrito neste evento")
            self.assertNotContains(empty_response, "Nenhum participante para este filtro")
            self.assert_totals(empty_response, 0, 0, 0)
            for result, selected_value in ((response, "not_checked_in"), (empty_response, attendance)):
                self.assertContains(result, 'name="attendance"')
                self.assertContains(result, "Filtrar")
                selected = [o["value"] for o in AttendanceHTML(result).options if "selected" in o]
                self.assertEqual(selected, [selected_value])

    def test_parametros_invalidos_seguem_padrao_de_fallback_e_pagina_404(self):
        for attendance in ("invalido", "", "CHECKED_IN"):
            response = self.client.get(self.url, {"attendance": attendance})
            self.assertEqual(response.context["attendance"], "all")
            self.assertEqual(response.context["paginator"].count, 2)
            self.assert_totals(response)
        for page in ("invalida", "0", "-1", "999"):
            self.assertEqual(self.client.get(self.url, {"page": page}).status_code, 404)
        self.assertEqual(self.client.get(self.url, {"page": "last"}).status_code, 200)

    def test_voluntario_sem_conta_permanece_na_listagem(self):
        volunteer = Volunteer.objects.create(cpf="98765432100")
        Subscription.objects.create(event=self.event, volunteer=volunteer)
        response = self.client.get(self.url)
        self.assertContains(response, f"Voluntário #{volunteer.pk} (conta não vinculada)")
        self.assert_totals(response, 3, 1, 2)

    def test_get_e_filtros_nao_alteram_credenciamento(self):
        before = list(Subscription.objects.order_by("pk").values())
        for attendance in ("all", "checked_in", "not_checked_in"):
            self.assertEqual(self.client.get(self.url, {"attendance": attendance}).status_code, 200)
        self.assertEqual(self.client.post(self.url).status_code, 405)
        self.assertEqual(list(Subscription.objects.order_by("pk").values()), before)

    def test_links_dos_detalhes_e_meus_eventos_abrem_uma_unica_tela(self):
        legacy_url = reverse("event:checked_in", args=[self.event.slug])
        for enabled in (False, True):
            self.event.check_in_activated = enabled
            self.event.save()
            details = self.client.get(self.event.get_absolute_url())
            self.assertEqual(AttendanceHTML(details).links.count(self.url), 1)
            mine = self.client.get(reverse("event:list_my_events"))
            for response in (details, mine):
                self.assertContains(response, f'href="{self.url}"')
                self.assertContains(response, "Acompanhamento de presença")
                self.assertNotContains(response, f'href="{legacy_url}"')
                self.assertNotContains(response, 'title="Check-in"')

    def test_tela_unificada_mantem_design_e_leitor_quando_habilitado(self):
        for enabled in (False, True):
            self.event.check_in_activated = enabled
            self.event.save()
            response = self.client.get(self.url)
            self.assertTemplateUsed(response, "organization/event/checkin_list.html")
            self.assertContains(response, "checkin-row")
            self.assertContains(response, "Inscrição")
            self.assertContains(response, "data-avatar-seed=")
            for markup in ('id="open-checkin-scanner"', '<dialog id="checkin-scanner"', "getUserMedia"):
                if enabled:
                    self.assertContains(response, markup)
                else:
                    self.assertNotContains(response, markup)
            if not enabled:
                endpoint = reverse("event:check_in", args=[self.event.slug, self.joao.volunteer.pk])
                self.assertEqual(self.client.post(endpoint).status_code, 404)
                self.pending.refresh_from_db()
                self.assertIsNone(self.pending.showed_up_at)
        # O leitor permanece disponível mesmo quando o filtro não tem resultados.
        self.pending.showed_up_at = T0
        self.pending.save()
        response = self.client.get(self.url, {"attendance": "not_checked_in"})
        self.assertContains(response, "Nenhum participante para este filtro")
        self.assertContains(response, 'id="open-checkin-scanner"')

    def test_url_antiga_redireciona_preservando_parametros_e_permissoes(self):
        legacy_url = reverse("event:checked_in", args=[self.event.slug])
        params = {"attendance": "checked_in", "page": "1", "source": ["details", "management"]}
        response = self.client.get(legacy_url, params)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(urlsplit(response.url).path, self.url)
        self.assertEqual(parse_qs(urlsplit(response.url).query), {
            "attendance": ["checked_in"], "page": ["1"], "source": params["source"],
        })
        final = self.client.get(response.url)
        self.assertEqual(list(final.context["subscriptions"]), [self.checked])
        self.assert_totals(final)
        self.client.force_login(self.vizinha)
        self.assertEqual(self.client.get(legacy_url).status_code, 404)
        for user in (self.clara, self.sem_perfil):
            self.client.force_login(user)
            self.assertEqual(self.client.get(legacy_url).status_code, 403)
        self.client.logout()
        self.assertEqual(self.client.get(legacy_url).status_code, 302)

    def test_sem_credenciamento_mostra_aviso_inscritos_e_linhas_neutras(self):
        self.event.check_in_activated = False
        self.event.save()
        response = self.client.get(self.url)
        self.assertContains(response, "Participantes do evento")
        self.assertContains(response, "Credenciamento não habilitado")
        self.assertContains(response, "Inscritos")
        self.assertContains(response, self.clara.name)
        self.assertContains(response, self.joao.name)
        self.assertContains(response, "Inscrição")
        for markup in (
            'name="attendance"', 'aria-label="Filtro de credenciamento"',
            "Credenciados", "Não credenciado", "Aguardando credenciamento",
            "border-red-400", "bg-red-50/60", "text-red-900",
            'id="open-checkin-scanner"', '<dialog id="checkin-scanner"', "getUserMedia",
        ):
            self.assertNotContains(response, markup)
        self.assertContains(response, "Exportar CSV")
        self.assertContains(response, "Exportar Excel")
        self.assertEqual(list(response.context["subscriptions"]), [self.checked, self.pending])

    def test_sem_credenciamento_ignora_filtro_antigo_e_remove_da_paginacao(self):
        self.event.check_in_activated = False
        self.event.save()
        self.add_participants(10, checked_in=False)
        response = self.client.get(self.url, {
            "attendance": "checked_in", "page": 2, "source": ["details", "management"],
        })
        self.assertEqual(response.context["attendance"], "all")
        self.assertEqual(response.context["paginator"].count, 12)
        self.assertEqual(len(response.context["subscriptions"]), 4)
        html = AttendanceHTML(response)
        pagination_links = [link for link in html.links if "page=" in link]
        self.assertTrue(pagination_links)
        for link in pagination_links:
            query = parse_qs(urlsplit(link).query)
            self.assertNotIn("attendance", query)
            self.assertEqual(query["source"], ["details", "management"])
        self.assertFalse(any(i.get("name") == "attendance" for i in html.inputs))
        self.event.check_in_activated = True
        self.event.save()
        response = self.client.get(self.url, {"attendance": "checked_in"})
        self.assertContains(response, 'name="attendance"')
        self.assertEqual(list(response.context["subscriptions"]), [self.checked])

    def test_sem_credenciamento_e_sem_inscritos_mantem_aviso_e_exportacoes(self):
        self.event.check_in_activated = False
        self.event.save()
        self.event.subscriptions.all().delete()
        response = self.client.get(self.url, {"attendance": "checked_in"})
        self.assertContains(response, "Credenciamento não habilitado")
        self.assertContains(response, "Nenhum inscrito neste evento")
        self.assertContains(response, "conterão apenas o cabeçalho")
        self.assertContains(response, "Exportar CSV")
        self.assertContains(response, "Exportar Excel")
        self.assertNotContains(response, "Nenhum participante para este filtro")
        self.assertNotContains(response, 'name="attendance"')
