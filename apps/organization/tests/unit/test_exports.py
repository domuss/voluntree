"""Codificação CSV e proteção de fórmulas sem acesso ao banco."""

import csv
from io import StringIO
from types import SimpleNamespace

from django.test import SimpleTestCase, tag

from apps.organization.exports import participants_csv, safe_csv_text


@tag("unit")
class CSVTextTests(SimpleTestCase):
    def test_formulas_inclusive_apos_espacos_controles_e_formatacao(self):
        for prefix in ("", " ", "\t", "\r\n", "\x00", "\x01", "\x1f", "\x7f", "\u0085", "\u00a0", "\ufeff", "\u200b", " \t\ufeff "):
            for formula in ("=1+1", "+1", "-1", "@SUM(1;2)"):
                with self.subTest(prefix=repr(prefix), formula=formula):
                    value = prefix + formula
                    self.assertEqual(safe_csv_text(value), "'" + value)

    def test_controles_iniciais_recebem_protecao_mesmo_sem_formula(self):
        for value in ("\tMaria", "\rJoão", "\nNome", "\x00Nome", "\ufeffNome", " \u200bNome", "\t", "\ufeff"):
            with self.subTest(value=repr(value)):
                self.assertEqual(safe_csv_text(value), "'" + value)

    def test_textos_comuns_preservam_acentos_espacos_aspas_e_quebras(self):
        for value in ("", " ", "Ana", "  João", "D'Ávila", "Ana-Maria", "nome@example.com", 'João; "Silva"\r\nLinha', "Já 'protegido", "'=1+1"):
            with self.subTest(value=value):
                self.assertEqual(safe_csv_text(value), value)

    def test_csv_com_controles_e_separadores_pode_ser_lido_por_parser(self):
        names = ['João; "Silva"\r\nLinha', "\x00=1", "\t+1", "\ufeff@SUM(1;2)", "María, D’Ávila"]
        subscriptions = [SimpleNamespace(
            volunteer=SimpleNamespace(user=SimpleNamespace(name=name)),
            showed_up=index % 2 == 0,
        ) for index, name in enumerate(names)]
        event = SimpleNamespace(slug="evento", pk=42)
        response = participants_csv(event, subscriptions)
        rows = list(csv.reader(StringIO(response.content.decode("utf-8-sig"), newline=""), delimiter=";"))
        self.assertEqual(rows, [["Nome", "Situação de credenciamento"]] + [
            [safe_csv_text(name), "Credenciado" if index % 2 == 0 else "Não credenciado"]
            for index, name in enumerate(names)
        ])

    def test_metadados_do_evento_nao_injetam_caminhos_ou_cabecalhos_no_nome(self):
        for slug in ('../../Evento\r\n"; injetado', "\r\n/../", "São João"):
            with self.subTest(slug=slug):
                response = participants_csv(SimpleNamespace(slug=slug, pk=42), [])
                self.assertRegex(response["Content-Disposition"], r'^attachment; filename="participantes-[a-z0-9_-]+-42-\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}\.csv"$')
