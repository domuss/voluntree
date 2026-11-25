"""Exportações de participantes em CSV e Excel, com dados tratados como texto."""

import csv
import unicodedata
from io import BytesIO

from xlsxwriter import Workbook

from django.http import HttpResponse
from django.utils import timezone
from django.utils.http import content_disposition_header
from django.utils.text import slugify


def safe_csv_text(value: str) -> str:
    """Acrescenta apóstrofo a fórmulas, inclusive após prefixos invisíveis.

    Espaços Unicode, controles (Cc) e formatação (Cf) são ignorados apenas
    na detecção. Controles/formatação no início também recebem proteção.
    O conteúdo original é preservado e nenhum dado é salvo no banco.
    """
    has_controls = False
    for character in value:
        is_control = unicodedata.category(character) in {"Cc", "Cf"}
        if character.isspace() or is_control:
            has_controls = has_controls or is_control
            continue
        if has_controls or character in "=+-@":
            return "'" + value
        return value
    return "'" + value if has_controls else value


PARTICIPANT_HEADERS = ("Nome", "Situação de credenciamento")


def _export_response(event, extension, content_type):
    generated_at = timezone.localtime().strftime("%Y-%m-%d_%H-%M-%S")
    event_slug = slugify(event.slug) or "evento"
    filename = f"participantes-{event_slug}-{event.pk}-{generated_at}.{extension}"
    response = HttpResponse(content_type=content_type)
    response["Content-Disposition"] = content_disposition_header(True, filename)
    response["Cache-Control"] = "private, no-store"
    return response


def _participant_rows(subscriptions):
    for subscription in subscriptions:
        user = subscription.volunteer.user
        if user is None:
            name = f"Voluntário #{subscription.volunteer_id} (conta não vinculada)"
        else:
            name = user.name or user.username or "Voluntário sem nome"
        status = "Credenciado" if subscription.showed_up else "Não credenciado"
        yield (name, status)


def participants_csv(event, subscriptions):
    response = _export_response(event, "csv", "text/csv; charset=utf-8")
    response.write("\ufeff")
    writer = csv.writer(response, delimiter=";", quoting=csv.QUOTE_ALL)
    writer.writerow([safe_csv_text(value) for value in PARTICIPANT_HEADERS])
    for row in _participant_rows(subscriptions):
        writer.writerow([safe_csv_text(value) for value in row])
    return response


def participants_xlsx(event, subscriptions):
    response = _export_response(
        event, "xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    with BytesIO() as output:
        with Workbook(output, {
            "in_memory": True, "strings_to_formulas": False, "strings_to_urls": False,
        }) as workbook:
            sheet = workbook.add_worksheet("Participantes")
            text_format = workbook.add_format({"num_format": "@", "text_wrap": True, "valign": "top"})
            header_format = workbook.add_format({
                "bold": True, "font_color": "#FFFFFF", "bg_color": "#047857",
                "text_wrap": True, "valign": "vcenter",
            })
            sheet.set_column(0, 0, 48, text_format)
            sheet.set_column(1, 1, 32, text_format)
            sheet.set_row(0, 30)
            sheet.freeze_panes(1, 0)
            for column, value in enumerate(PARTICIPANT_HEADERS):
                sheet.write_string(0, column, value, header_format)
            last_row = 0
            for last_row, values in enumerate(_participant_rows(subscriptions), start=1):
                for column, value in enumerate(values):
                    # write_string mantém o valor original como texto, nunca fórmula/URL.
                    sheet.write_string(last_row, column, value, text_format)
            sheet.autofilter(0, 0, last_row, 1)
        response.write(output.getvalue())
    return response
