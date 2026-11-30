# Testes por app

Cada app tem duas pastas de testes, uma por categoria:

```text
apps/
  core/tests/         # configuração, navegação e permissões gerais
    unit/test_geral.py, test_middleware.py
    functional/test_features.py
  organization/tests/
    unit/test_eventos.py, test_models.py, test_forms.py, test_views.py
    functional/test_features.py
  volunteer/tests/
    unit/test_volunteer.py, test_models.py
    functional/test_features.py
  user/tests/
    unit/test_forms.py, test_models.py, test_admin.py, test_mixins.py
    functional/test_features.py
  social/tests/
    unit/test_forms.py, test_models.py, test_views.py
    functional/test_features.py
```

`unit` verifica um componente isolado, como modelo, formulário, mixin, middleware, admin ou função/método de view, sem passar pelo cliente HTTP. Usa `SimpleTestCase` quando a regra não depende de banco, com ORM e relógio simulados quando necessário. Usa `TestCase` quando a regra é a própria persistência, como constraints, `auto_now`, cascata, `PROTECT`, formulários completos e consultas, conforme a [spec de unitários](../../../tests-specs/unitarios/README.md). Views entram em `unit` quando são chamadas diretamente com `RequestFactory`, sem URLs, middleware nem templates. As verificações locais de configuração ficam em `core/unit`.

O índice de execução aponta **um teste de referência por feature**. Na Sprint 3, esses testes podem estar em `test_features.py` ou no módulo funcional do fluxo. Os testes complementares cobrem as variações de cada critério. [Rastreabilidade por feature](../../../reports/features.md).

Os dados e o relógio compartilhados ficam no próprio `apps/core/tests/__init__.py`. O decorador `case` só coloca o ID e a variação da spec na descrição exibida pelo unittest; não registra, seleciona ou executa testes.

## Execução global

O runner padrão do Django já executa os cinco apps juntos. As tags permitem escolher cada categoria sem criar outro runner ou uma suíte que duplique testes:

```bash
# Unitários
.venv/bin/python manage.py test apps --tag=unit --verbosity 2

# Funcionais
.venv/bin/python manage.py test apps --tag=functional --verbosity 2

# As duas categorias juntas
.venv/bin/python manage.py test apps --verbosity 2
```

A navegação de retorno também tem testes JavaScript sem dependências externas.
Com Node.js disponível, execute:

```bash
node apps/core/tests/js/navigation.test.cjs
```

Os comandos retornam código diferente de zero enquanto existirem falhas da aplicação registradas nos testes. Teste com falha não significa ausência de automação: significa que o resultado observado divergiu do esperado.

A execução da Sprint 3 usa uma seleção por suíte no runner do Django. O relatório tem os comandos para repetir a rodada em um PostgreSQL de teste. [Reprodução da Sprint 3](../../../reports/sprint-3.md#reprodução-e-limites).

## Execução por app ou funcionalidade

```bash
.venv/bin/python manage.py test apps.volunteer.tests
.venv/bin/python manage.py test apps.organization.tests --tag=functional
.venv/bin/python manage.py test apps.user.tests --tag=unit

# Um teste específico
.venv/bin/python manage.py test apps.volunteer.tests.functional.test_features.FeatureInscricoesTests.test_feature_30542_cancelamento_de_inscricao
```

## Evidências e limites

Os [relatórios](../../../reports/README.md) usam os logs de execução do Django. Cada execução registrada fica em uma pasta com a data, para não deslocar as linhas citadas pelos relatórios anteriores:

```bash
mkdir -p reports/evidencias/AAAA-MM-DD
.venv/bin/python manage.py test apps --tag=unit --verbosity 2 > reports/evidencias/AAAA-MM-DD/unit.log 2>&1
.venv/bin/python manage.py test apps --tag=functional --verbosity 2 > reports/evidencias/AAAA-MM-DD/functional.log 2>&1
.venv/bin/python manage.py test apps --verbosity 2 > reports/evidencias/AAAA-MM-DD/todos.log 2>&1
```

No Windows, use `.venv\Scripts\python.exe` e defina `PYTHONIOENCODING=utf-8` para os acentos saírem corretos no log.

Os relatórios Markdown são documentos de execução, sem catálogo, gerador ou formato proprietário. Os IDs das specs ficam nas descrições dos testes e os métodos adicionais usam nomes descritivos.

O relógio dos testes que usam `ScenarioMixin` é T0 = 14/05/2030 09:00 em America/Fortaleza. O e-mail fica em locmem e o banco de desenvolvimento não recebe a massa de teste. O hasher rápido é usado somente nas fixtures dos testes.

Os testes funcionais executam requisições HTTP e validam respostas e persistência. Eles não executam JavaScript, seletor nativo, câmera, CSS ou modais. As screenshots anteriores foram preservadas nos relatórios como evidência histórica identificada; não são apresentadas como resultado de uma nova execução visual. Não há dependência de Playwright nem pasta de testes de navegador.
