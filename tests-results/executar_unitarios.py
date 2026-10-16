#!/usr/bin/env python3
"""Executa os testes existentes e registra log, CSV, JSON e relatório Markdown."""

import argparse
import contextlib
import csv
import datetime as dt
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
import traceback
import unittest


ROOT = Path(__file__).resolve().parents[1]
LEGACY = "apps.volunteer.tests.unit.subscriptionTestCase"


class RecordedResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.records = {}

    def startTest(self, test):
        super().startTest(test)
        self.records[test.id()] = {
            "teste_id": test.id(), "tipo": "Unitário", "status": "Não executado",
            "categoria": "", "detalhes": [], "duracao_s": 0,
        }
        self.started_at = time.monotonic()

    def stopTest(self, test):
        self.records[test.id()]["duracao_s"] = round(time.monotonic() - self.started_at, 4)
        super().stopTest(test)

    def record_problem(self, test, err, category, status):
        record = self.records[test.id()]
        record.update(status=status, categoria=category)
        record["detalhes"].append(f"{err[0].__name__}: {str(err[1])[:1500]}")

    def addSuccess(self, test):
        super().addSuccess(test)
        self.records[test.id()].update(status="Passou", categoria="Sucesso")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.record_problem(test, err, "Falha de asserção", "Falhou")

    def addError(self, test, err):
        super().addError(test, err)
        if test.id() not in self.records:
            self.records[test.id()] = {
                "teste_id": test.id(), "tipo": "Unitário", "status": "Não executado",
                "categoria": "", "detalhes": [], "duracao_s": 0,
            }
        setup_error = any(
            frame.name in {"_callSetUp", "setUpClass", "setUpModule"}
            for frame in traceback.extract_tb(err[2])
        )
        self.record_problem(
            test, err, "Erro de preparação" if setup_error else "Erro de execução",
            "Bloqueado" if setup_error else "Falhou",
        )

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        record = self.records[test.id()]
        record.update(status="Bloqueado", categoria="Ignorado pelo framework")
        record["detalhes"].append(reason)

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err is not None:
            self.record_problem(test, err, "Falha/erro em subteste", "Falhou")
            self.records[test.id()]["detalhes"][-1] = (
                f"{subtest}: {self.records[test.id()]['detalhes'][-1]}"
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--somente-descobertos", action="store_true",
        help="Não acrescentar o teste de inscrição fora do padrão test*.py.",
    )
    args = parser.parse_args()
    os.chdir(ROOT)
    sys.path.insert(0, str(ROOT))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    import django
    django.setup()
    from django.test.runner import DiscoverRunner

    class TextRunner(unittest.TextTestRunner):
        resultclass = RecordedResult

    class Runner(DiscoverRunner):
        test_runner = TextRunner
        last_result = None

        def build_suite(self, *args_, **kwargs):
            suite = super().build_suite(*args_, **kwargs)
            if not args.somente_descobertos:
                suite.addTests(unittest.defaultTestLoader.loadTestsFromName(LEGACY))
                self.log("Acrescentado explicitamente: " + LEGACY)
            return suite

        def run_suite(self, suite, **kwargs):
            self.last_result = super().run_suite(suite, **kwargs)
            return self.last_result

    start = dt.datetime.now(dt.timezone.utc)
    stamp = start.strftime("%Y%m%dT%H%M%S%fZ")
    folder = ROOT / "tests-results" / "execucoes" / f"{stamp}-unitarios"
    folder.mkdir(parents=True, exist_ok=False)
    runner = Runner(verbosity=2, interactive=False)
    infrastructure_error = ""
    with (folder / "execucao.log").open("w") as log:
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            try:
                exit_code = int(bool(runner.run_tests(["."])))
            except Exception:
                infrastructure_error = traceback.format_exc()
                log.write(infrastructure_error)
                exit_code = 2
    end = dt.datetime.now(dt.timezone.utc)
    result = runner.last_result
    rows = list(result.records.values()) if result else []
    inventory_path = ROOT / "tests-specs" / "unitarios.csv"
    inventory = {}
    if inventory_path.exists():
        with inventory_path.open() as source:
            inventory = {row["teste_id"]: row for row in csv.DictReader(source)}
    for row in rows:
        mapping = inventory.get(row["teste_id"], {})
        row.update(
            us_ids=mapping.get("us_ids", ""), ca_ids=mapping.get("ca_ids", ""),
            sprints=mapping.get("sprints", ""), evidencia="execucao.log",
        )
    counts = {s: sum(row["status"] == s for row in rows)
              for s in ["Passou", "Falhou", "Bloqueado", "Não executado"]}
    git = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True)
    dirty = subprocess.run(["git", "status", "--short"], capture_output=True, text=True)
    metadata = {
        "execucao_id": folder.name, "tipo": "Unitário", "escopo": "Regressão da baseline atual",
        "sprint": "Transversal; vínculos por teste no CSV",
        "inicio_utc": start.isoformat(), "fim_utc": end.isoformat(),
        "duracao_s": round((end - start).total_seconds(), 4),
        "baseline_commit": git.stdout.strip(), "alteracoes_locais": dirty.stdout.splitlines(),
        "comando": " ".join([sys.executable, *sys.argv]),
        "python": platform.python_version(), "django": django.get_version(),
        "plataforma": platform.platform(), "banco": "SQLite de teste em memória",
        "settings": os.environ["DJANGO_SETTINGS_MODULE"],
        "inclui_inscricao_explicita": not args.somente_descobertos,
        "total_metodos": len(rows), "resultados": counts,
        "eventos_falha_unittest": len(result.failures) if result else 0,
        "eventos_erro_unittest": len(result.errors) if result else 0,
        "codigo_saida": exit_code, "erro_infraestrutura": infrastructure_error,
        "status_suite": "APROVADA" if exit_code == 0 and rows and counts["Passou"] == len(rows) else "REPROVADA",
        "status_build": "NÃO AVALIADA — aceitação funcional e MTP pendentes",
        "bugs_publicados_openproject": None,
        "testes": rows,
    }
    (folder / "resultados.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    fields = ["teste_id", "tipo", "sprints", "us_ids", "ca_ids", "status", "categoria", "duracao_s", "detalhes", "evidencia"]
    with (folder / "resultados.csv").open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({**row, "detalhes": "\n".join(row["detalhes"])})
    report = f"# Execução {folder.name}\n\n"
    report += f"**Tipo:** testes unitários. **Escopo:** regressão da baseline atual; não representa execução dos casos funcionais das sprints.\n\n"
    report += f"**Baseline:** `{metadata['baseline_commit']}` com alterações locais registradas em resultados.json.\n\n"
    report += f"**Ambiente:** Python {metadata['python']}; Django {metadata['django']}; SQLite de teste em memória; `{metadata['plataforma']}`.\n\n"
    report += f"**Início/fim UTC:** {start.isoformat()} / {end.isoformat()}. **Duração:** {metadata['duracao_s']}s.\n\n"
    report += f"**Comando:** `{metadata['comando']}`. **Código de saída:** {exit_code}.\n\n"
    report += "| Status | Métodos |\n| --- | ---: |\n" + "".join(f"| {s} | {n} |\n" for s,n in counts.items())
    percentage = f"{100 * counts['Passou'] / len(rows):.2f}%" if rows else "N/A"
    report += f"\n**Total:** {len(rows)} métodos; aprovação: {percentage} do total inventariado nesta execução.\n\n"
    report += "| Módulo | Total | Passou | Falhou | Bloqueado | Não executado |\n| --- | ---: | ---: | ---: | ---: | ---: |\n"
    for module in sorted({row['teste_id'].split('.tests')[0] for row in rows}):
        module_rows = [row for row in rows if row['teste_id'].split('.tests')[0] == module]
        values = [len(module_rows)] + [sum(row['status'] == status for row in module_rows) for status in counts]
        report += f"| {module} | " + " | ".join(map(str, values)) + " |\n"
    report += "\n"
    report += f"**Eventos do unittest:** {metadata['eventos_falha_unittest']} falhas e {metadata['eventos_erro_unittest']} erros. Subtestes podem gerar vários eventos para um único método; esses eventos não são somados ao total de métodos.\n\n"
    report += f"**Suíte unitária:** {metadata['status_suite']}. **Build:** {metadata['status_build']}.\n\n"
    report += "**Aceitação e confirmação:** casos funcionais não executados por este comando. Nenhum bug/melhoria foi publicado no OpenProject; quantidades abertas/fechadas no sistema externo não foram consultadas. Para confirmação de correções, informar os IDs reais e executar novo ciclo.\n\n"
    report += "**Evidências:** [log completo](execucao.log), [casos por método](resultados.csv), [metadados e detalhes](resultados.json).\n\n"
    report += "| Método com problema | Status | Categoria |\n| --- | --- | --- |\n"
    for row in rows:
        if row['status'] != 'Passou':
            report += f"| `{row['teste_id']}` | {row['status']} | {row['categoria']} |\n"
    if infrastructure_error:
        report += "\n**Impedimento de infraestrutura:** a execução não foi concluída; consultar o log. Os totais parciais não aprovam a suíte.\n"
    (folder / "relatorio.md").write_text(report)
    print(f"Relatório: {folder.relative_to(ROOT)}/relatorio.md")
    print(f"Resultado: {counts}; código de saída {exit_code}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
