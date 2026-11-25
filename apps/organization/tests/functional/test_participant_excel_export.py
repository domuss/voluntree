"""O Excel deve cumprir os mesmos contratos de consulta e acesso do CSV."""

import re
from io import BytesIO
from xml.etree import ElementTree
from zipfile import ZipFile

from django.urls import reverse
from openpyxl import load_workbook

from apps.organization.tests.functional import test_participant_export as csv_tests


def read_xlsx_rows(test, content):
    """Valida o workbook e lê strings OOXML sem perder escapes de controles.

    openpyxl deixa escapes como _x000D_ nos valores de shared strings.
    Decodificar o XML original uma única vez também preserva textos literais
    como _x000D_, que o gerador representa como _x005F_x000D_.
    """
    workbook = load_workbook(BytesIO(content), data_only=False)
    try:
        test.assertEqual(workbook.sheetnames, ["Participantes"])
        test.assertEqual(workbook.active.max_column, 2)
        for row in workbook.active:
            for cell in row:
                test.assertEqual(cell.data_type, "s")
                test.assertIsNone(cell.hyperlink)
                if cell.row > 1:
                    test.assertEqual(cell.number_format, "@")
    finally:
        workbook.close()
    namespace = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with ZipFile(BytesIO(content)) as archive:
        test.assertIsNone(archive.testzip())
        strings = ElementTree.fromstring(archive.read("xl/sharedStrings.xml"))
        values = [re.sub(
            r"_x([0-9A-Fa-f]{4})_", lambda match: chr(int(match[1], 16)),
            "".join(node.itertext()),
        ) for node in strings]
        sheet = ElementTree.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        test.assertFalse(sheet.findall(".//m:f", namespace))
        return [[values[int(cell.find("m:v", namespace).text)] for cell in row]
                for row in sheet.findall("m:sheetData/m:row", namespace)]


class ParticipantExcelExportTests(csv_tests.ParticipantExportTests):
    url_name = "event:export_participants_excel"
    file_extension = "xlsx"
    content_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    export_label = "Exportar Excel"
    formula_prefix = ""

    def rows(self, response):
        self.assertEqual(response.status_code, 200)
        return read_xlsx_rows(self, response.content)

    def assert_file_encoding(self, response):
        self.assertTrue(response.content.startswith(b"PK"))

    def test_excel_preserva_textos_que_parecem_erros_urls_ou_escapes_ooxml(self):
        for name in ("#N/A", "#REF!", "00123", "https://example.com", "mailto:teste@example.com", "_x000D_", "_x0000_", "🪴 José & Maria <Silva>"):
            with self.subTest(name=name):
                self.clara.name = name
                self.clara.save()
                response = self.client.get(self.url, {"attendance": "checked_in"})
                self.assertEqual(self.rows(response), [csv_tests.HEADER, [name, "Credenciado"]])

    def test_csv_continua_disponivel_junto_com_excel(self):
        response = self.client.get(self.list_url)
        self.assertContains(response, "Exportar CSV")
        self.assertContains(response, "Exportar Excel")
        csv_response = self.client.get(reverse("event:export_participants", args=[self.event.slug]))
        self.assertEqual(csv_response["Content-Type"], "text/csv; charset=utf-8")
        self.assertTrue(csv_response.content.startswith(b"\xef\xbb\xbf"))
