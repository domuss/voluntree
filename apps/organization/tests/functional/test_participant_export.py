"""Contratos de exportação, também reutilizados pela validação de Excel."""

import codecs
import csv
from datetime import datetime, timezone
from io import StringIO
from urllib.parse import parse_qs, urlsplit

from django.db import connection
from django.test import TestCase, tag
from django.test.utils import CaptureQueriesContext
from django.urls import reverse

from apps.core.tests import ScenarioMixin, T0
from apps.organization.tests.functional.test_attendance import AttendanceHTML
from apps.volunteer.models import Subscription, Volunteer


HEADER = ["Nome", "Situação de credenciamento"]


@tag("functional")
class ParticipantExportTests(ScenarioMixin, TestCase):
    url_name = "event:export_participants"
    file_extension = "csv"
    content_type = "text/csv; charset=utf-8"
    export_label = "Exportar CSV"
    formula_prefix = "'"

    def export_url(self, slug):
        return reverse(self.url_name, args=[slug])

    def setUp(self):
        super().setUp()
        self.url = self.export_url(self.event.slug)
        self.list_url = reverse("event:event_attendance", args=[self.event.slug])
        self.checked = Subscription.objects.create(
            event=self.event, volunteer=self.clara.volunteer, showed_up_at=T0
        )
        self.pending = Subscription.objects.create(
            event=self.event, volunteer=self.joao.volunteer
        )
        self.client.force_login(self.casa)

    def rows(self, response):
        self.assertEqual(response.status_code, 200)
        return list(csv.reader(StringIO(response.content.decode("utf-8-sig"), newline=""), delimiter=";"))

    def assert_file_encoding(self, response):
        self.assertTrue(response.content.startswith(codecs.BOM_UTF8))

    def add_participants(self, count, checked_in=False):
        subscriptions = []
        for index in range(count):
            # Nomes repetidos verificam o desempate pela inscrição.
            name = f"Participante {index // 2:02d}"
            user = self.make_user(f"export{index}", name=name)
            volunteer = Volunteer.objects.create(user=user, cpf=f"{index:011d}")
            subscriptions.append(Subscription.objects.create(
                event=self.event, volunteer=volunteer,
                showed_up_at=T0 if checked_in else None,
            ))
        return subscriptions

    def test_resposta_autorizada_tem_so_nome_situacao_e_cabecalhos_de_download(self):
        response = self.client.get(self.url)
        self.assertEqual(self.rows(response), [
            HEADER, [self.clara.name, "Credenciado"], [self.joao.name, "Não credenciado"],
        ])
        self.assertEqual(response["Content-Type"], self.content_type)
        self.assertTrue(response["Content-Disposition"].startswith('attachment; filename="'))
        self.assertEqual(response["Cache-Control"], "private, no-store")
        self.assert_file_encoding(response)
        self.assertNotIn(self.clara.email.encode(), response.content)
        self.assertNotIn(self.clara.volunteer.cpf.encode(), response.content)
        self.assertFalse(self.event.check_in_activated)

    def test_anonimo_e_perfis_sem_organizacao_nao_baixam_arquivo(self):
        self.client.logout()
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(urlsplit(response.url).path, reverse("user:login"))
        self.assertEqual(parse_qs(urlsplit(response.url).query)["next"], [self.url])
        for user in (self.clara, self.sem_perfil, self.admin):
            with self.subTest(user=user.username):
                self.client.force_login(user)
                response = self.client.get(self.url)
                self.assertEqual(response.status_code, 403)
                self.assertNotIn("Content-Disposition", response)

    def test_outra_organizacao_url_direta_e_troca_de_evento_sao_bloqueadas_antes_da_consulta(self):
        self.client.force_login(self.vizinha)
        with CaptureQueriesContext(connection) as queries:
            response = self.client.get(self.url, {"attendance": "checked_in", "page": 2})
        self.assertEqual(response.status_code, 404)
        self.assertNotIn("Content-Disposition", response)
        self.assertFalse(any('"volunteer_subscription"' in q["sql"] for q in queries))
        self.client.force_login(self.casa)
        for slug in (self.other_event.slug, "evento-inexistente"):
            response = self.client.get(self.export_url(slug))
            self.assertEqual(response.status_code, 404)
            self.assertNotIn("Content-Disposition", response)

    def test_eventos_e_situacoes_permanecem_isolados(self):
        Subscription.objects.create(event=self.other_event, volunteer=self.clara.volunteer)
        Subscription.objects.create(event=self.other_event, volunteer=self.joao.volunteer, showed_up_at=T0)
        user = self.make_user("outroevento", name="Somente outro evento")
        volunteer = Volunteer.objects.create(user=user, cpf="12345678901")
        Subscription.objects.create(event=self.other_event, volunteer=volunteer, showed_up_at=T0)
        self.assertEqual(self.rows(self.client.get(self.url)), [
            HEADER, [self.clara.name, "Credenciado"], [self.joao.name, "Não credenciado"],
        ])
        self.assertEqual(self.rows(self.client.get(self.url, {"attendance": "checked_in"})), [
            HEADER, [self.clara.name, "Credenciado"],
        ])
        self.assertEqual(self.rows(self.client.get(self.url, {"attendance": "not_checked_in"})), [
            HEADER, [self.joao.name, "Não credenciado"],
        ])

    def test_exporta_todas_as_paginas_na_ordem_da_listagem_com_desempate_estavel(self):
        added = self.add_participants(19)
        first = self.client.get(self.list_url)
        self.assertEqual(len(first.context["subscriptions"]), 8)
        expected = []
        listed_ids = []
        for page in range(1, first.context["paginator"].num_pages + 1):
            response = self.client.get(self.list_url, {"page": page})
            for subscription in response.context["subscriptions"]:
                listed_ids.append(subscription.pk)
                expected.append([
                    subscription.volunteer.user.name,
                    "Credenciado" if subscription.showed_up else "Não credenciado",
                ])
        self.assertEqual(listed_ids, [self.checked.pk, self.pending.pk] + [s.pk for s in added])
        for page in (1, 2, 999, "invalida"):
            with self.subTest(page=page):
                rows = self.rows(self.client.get(self.url, {"page": page}))
                self.assertEqual(rows, [HEADER] + expected)
                self.assertEqual(len(rows), 22)

    def test_filtros_usam_mesma_consulta_e_fallback_da_listagem(self):
        self.event.check_in_activated = True
        self.event.save()
        self.add_participants(12, checked_in=True)
        for attendance in ("all", "checked_in", "not_checked_in", "invalido", ""):
            with self.subTest(attendance=attendance):
                first = self.client.get(self.list_url, {"attendance": attendance})
                expected = []
                for page in range(1, first.context["paginator"].num_pages + 1):
                    listing = self.client.get(self.list_url, {"attendance": attendance, "page": page})
                    expected.extend([
                        s.volunteer.user.name, "Credenciado" if s.showed_up else "Não credenciado"
                    ] for s in listing.context["subscriptions"])
                rows = self.rows(self.client.get(self.url, {"attendance": attendance, "page": 2}))
                self.assertEqual(rows, [HEADER] + expected)

    def test_coorganizadoras_exportam_sem_duplicar_inscricoes(self):
        self.event.organizers.add(self.other_org)
        for user in (self.casa, self.vizinha):
            self.client.force_login(user)
            self.assertEqual(self.rows(self.client.get(self.url)), [
                HEADER, [self.clara.name, "Credenciado"], [self.joao.name, "Não credenciado"],
            ])

    def test_cancelamento_remove_participante_do_arquivo(self):
        self.client.force_login(self.joao)
        self.client.post(reverse("volunteer:unsubscribe", args=[self.event.slug]))
        self.client.force_login(self.casa)
        self.assertEqual(self.rows(self.client.get(self.url)), [HEADER, [self.clara.name, "Credenciado"]])

    def test_nome_do_arquivo_seguro_identifica_evento_e_data_no_fuso_configurado(self):
        self.event.title = 'Ação São João; "Evento" /../\r\nTeste'
        self.event.save()
        url = self.export_url(self.event.slug)
        self.clock.return_value = datetime(2030, 5, 15, 1, 15, 30, tzinfo=timezone.utc)
        response = self.client.get(url)
        filename = f"participantes-{self.event.slug}-{self.event.pk}-2030-05-14_22-15-30.{self.file_extension}"
        self.assertEqual(response["Content-Disposition"], f'attachment; filename="{filename}"')
        self.assertRegex(filename, rf"^[a-zA-Z0-9_-]+\.{self.file_extension}$")
        self.assertEqual(self.rows(response)[0], HEADER)

    def test_evento_vazio_e_filtro_sem_resultados_geram_apenas_cabecalho(self):
        Subscription.objects.filter(event=self.event).update(showed_up_at=T0)
        self.assertEqual(self.rows(self.client.get(self.url, {"attendance": "not_checked_in"})), [HEADER])
        self.client.force_login(self.vizinha)
        empty_url = self.export_url(self.other_event.slug)
        for attendance in ("all", "checked_in", "not_checked_in"):
            self.assertEqual(self.rows(self.client.get(empty_url, {"attendance": attendance})), [HEADER])

    def test_acentos_separadores_aspas_e_quebras_sao_preservados_nas_celulas(self):
        name = 'João; Maria, "D’Ávila"\r\nLinha 2\nLinha 3\rFim'
        self.clara.name = name
        self.clara.save()
        response = self.client.get(self.url, {"attendance": "checked_in"})
        self.assertEqual(self.rows(response), [HEADER, [name, "Credenciado"]])

    def test_formulas_e_prefixos_ocultos_sao_texto_sem_alterar_banco(self):
        payloads = [
            '=HYPERLINK("https://example.com";"abrir")', "+1+1", "-1+1", "@SUM(1;2)",
            "  =1+1", "\t+1", "\r-1", "\n@SUM(1;2)", "\u00a0=1", "\ufeff+1",
            "\u200b-1", " \t\u200b@SUM(1;2)", '\t="Nome;\r\nextra"',
        ]
        for name in payloads:
            with self.subTest(name=repr(name)):
                self.clara.name = name
                self.clara.save()
                response = self.client.get(self.url, {"attendance": "checked_in"})
                self.assertEqual(self.rows(response), [HEADER, [self.formula_prefix + name, "Credenciado"]])
                self.clara.refresh_from_db()
                self.assertEqual(self.clara.name, name)

    def test_nomes_ausentes_e_contas_inativas_seguem_inscricoes_atuais(self):
        self.clara.name = ""
        self.clara.username = "=usuario"
        self.clara.is_active = False
        self.clara.save()
        volunteer = Volunteer.objects.create(cpf="98765432100")
        Subscription.objects.create(event=self.event, volunteer=volunteer)
        rows = self.rows(self.client.get(self.url))
        self.assertEqual(len(rows), 4)
        self.assertIn([self.formula_prefix + "=usuario", "Credenciado"], rows)
        self.assertIn([f"Voluntário #{volunteer.pk} (conta não vinculada)", "Não credenciado"], rows)

    def test_botao_envia_filtro_e_parametros_sem_pagina_e_preserva_tela(self):
        self.event.check_in_activated = True
        self.event.save()
        self.add_participants(10, checked_in=True)
        params = {
            "attendance": "checked_in", "page": 2,
            "order_by": "name", "source": ["details", "management"],
        }
        listing = self.client.get(self.list_url, params)
        links = [link for link in AttendanceHTML(listing).links if urlsplit(link).path == self.url]
        self.assertEqual(len(links), 1)
        self.assertEqual(parse_qs(urlsplit(links[0]).query), {
            "attendance": ["checked_in"], "order_by": ["name"], "source": params["source"],
        })
        self.assertContains(listing, f'class="btn btn-tonal" download>{self.export_label}</a>')
        self.assertEqual(len(self.rows(self.client.get(links[0]))), 12)
        after = self.client.get(self.list_url, params)
        self.assertEqual(after.context["page_obj"].number, 2)
        self.assertEqual(after.context["attendance"], "checked_in")
        self.assertEqual(after.context["totals"], listing.context["totals"])
        self.assertEqual(list(after.context["subscriptions"]), list(listing.context["subscriptions"]))

    def test_botao_disponivel_nos_estados_vazios_e_apenas_para_autorizados(self):
        self.event.check_in_activated = True
        self.event.save()
        self.pending.showed_up_at = T0
        self.pending.save()
        response = self.client.get(self.list_url, {"attendance": "not_checked_in"})
        self.assertContains(response, "Nenhum participante para este filtro")
        self.assertContains(response, "conterão apenas o cabeçalho")
        self.assertContains(response, self.export_label)
        self.client.force_login(self.vizinha)
        empty_list = reverse("event:event_attendance", args=[self.other_event.slug])
        response = self.client.get(empty_list)
        self.assertContains(response, "Nenhum inscrito neste evento")
        self.assertContains(response, "conterão apenas o cabeçalho")
        self.assertContains(response, self.export_label)
        self.assertEqual(self.client.get(self.list_url).status_code, 404)
        self.client.force_login(self.clara)
        self.assertEqual(self.client.get(self.list_url).status_code, 403)

    def test_download_nao_modifica_dados_e_so_permite_get(self):
        before = list(Subscription.objects.order_by("pk").values())
        self.rows(self.client.get(self.url))
        self.assertEqual(list(Subscription.objects.order_by("pk").values()), before)
        self.assertEqual(self.client.post(self.url).status_code, 405)

    def test_sem_credenciamento_tela_omite_situacoes_mas_exportacao_preserva(self):
        self.assertFalse(self.event.check_in_activated)
        self.add_participants(10, checked_in=True)
        listing = self.client.get(self.list_url, {
            "attendance": "checked_in", "page": 2, "source": "details",
        })
        self.assertContains(listing, "Credenciamento não habilitado")
        self.assertNotContains(listing, "Não credenciado")
        self.assertNotContains(listing, 'name="attendance"')
        self.assertEqual(listing.context["paginator"].count, 12)
        links = [link for link in AttendanceHTML(listing).links if urlsplit(link).path == self.url]
        self.assertEqual(len(links), 1)
        self.assertEqual(parse_qs(urlsplit(links[0]).query), {"source": ["details"]})
        rows = self.rows(self.client.get(links[0]))
        self.assertEqual(len(rows), 13)
        self.assertEqual(rows[0], HEADER)
        self.assertIn([self.clara.name, "Credenciado"], rows)
        self.assertIn([self.joao.name, "Não credenciado"], rows)
