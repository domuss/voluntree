# Testes por app

Cada app tem somente duas pastas de testes:

```text
apps/
  core/tests/         # configuração, navegação e permissões gerais
    unit/test_geral.py, test_middleware.py
    functional/test_geral.py, test_features.py
  organization/tests/
    unit/test_eventos.py, test_models.py, test_forms.py, test_views.py
    functional/test_eventos.py, test_features.py
  volunteer/tests/
    unit/test_volunteer.py, test_models.py
    functional/test_inscricoes.py, test_features.py
  user/tests/
    unit/test_forms.py, test_models.py, test_admin.py, test_mixins.py
    functional/test_contas.py, test_features.py
  social/tests/
    unit/test_forms.py, test_models.py, test_views.py
    functional/test_posts.py, test_features.py
```

`unit` verifica um componente isolado, como modelo, formulário, mixin, middleware, admin ou função/método de view, sem passar pelo cliente HTTP. Usa `SimpleTestCase` quando a regra não depende de banco, com ORM e relógio simulados quando necessário. Usa `TestCase` quando a regra é a própria persistência, como constraints, `auto_now`, cascata, `PROTECT`, formulários completos e consultas, conforme a [spec de unitários](../../../tests-specs/unitarios/README.md). Views entram em `unit` quando são chamadas diretamente com `RequestFactory`, sem URLs, middleware nem templates. As verificações locais de configuração ficam em `core/unit`.

`functional` usa o cliente HTTP do Django e o banco temporário: rotas, sessão, permissões, CSRF, redirecionamentos, páginas renderizadas e persistência vista pelo usuário. Cada app tem um `test_features.py` com **um teste por feature do OpenProject**, marcado com a tag `feature`, que percorre o fluxo principal da feature. Os demais arquivos de `functional` têm os cenários detalhados das specs: negativos, limites, permissões e variações. A rastreabilidade feature → teste está em [reports/features.md](../../../reports/features.md). Não há uma terceira categoria de testes.

Os dados e o relógio compartilhados ficam no próprio `apps/core/tests/__init__.py`. O decorador `case` só coloca o ID e a variação da spec na descrição exibida pelo unittest; não registra, seleciona ou executa testes.

## Execução global

O runner padrão do Django já executa os cinco apps juntos. As tags permitem escolher as categorias sem criar outro runner ou uma suíte que duplique testes:

```bash
# Todos os unitários
.venv/bin/python manage.py test apps --tag=unit --verbosity 2

# Um teste funcional por feature (subconjunto dos funcionais)
.venv/bin/python manage.py test apps --tag=feature --verbosity 2

# Todos os funcionais
.venv/bin/python manage.py test apps --tag=functional --verbosity 2

# Unitários e funcionais juntos
.venv/bin/python manage.py test apps --verbosity 2
```

Os comandos retornam código diferente de zero enquanto existirem falhas da aplicação registradas nos testes. Teste com falha não significa ausência de automação: significa que o resultado observado divergiu do esperado.

## Execução por app ou funcionalidade

```bash
.venv/bin/python manage.py test apps.volunteer.tests
.venv/bin/python manage.py test apps.organization.tests --tag=functional
.venv/bin/python manage.py test apps.user.tests --tag=unit

# Inscrição e cancelamento estão no app volunteer
.venv/bin/python manage.py test apps.volunteer.tests.functional.test_inscricoes.InscricaoTests
.venv/bin/python manage.py test apps.volunteer.tests.functional.test_inscricoes.CancelamentoTests
```

A suíte de `volunteer` também cobre listagem/paginação/isolamento das inscrições, IDs de outro usuário enviados no corpo, falta de inscrição, repetição do cancelamento, métodos HTTP, CSRF, autenticação e QRCode. A unicidade da inscrição no banco fica nos unitários do app.

## Evidências e limites

Os [relatórios](../../../reports/README.md) usam os logs de execução do Django. Cada execução registrada fica em uma pasta com a data, para não deslocar as linhas citadas pelos relatórios anteriores:

```bash
mkdir -p reports/evidencias/AAAA-MM-DD
.venv/bin/python manage.py test apps --tag=unit --verbosity 2 > reports/evidencias/AAAA-MM-DD/unit.log 2>&1
.venv/bin/python manage.py test apps --tag=feature --verbosity 2 > reports/evidencias/AAAA-MM-DD/feature.log 2>&1
.venv/bin/python manage.py test apps --tag=functional --verbosity 2 > reports/evidencias/AAAA-MM-DD/functional.log 2>&1
.venv/bin/python manage.py test apps --verbosity 2 > reports/evidencias/AAAA-MM-DD/todos.log 2>&1
```

No Windows, use `.venv\Scripts\python.exe` e defina `PYTHONIOENCODING=utf-8` para os acentos saírem corretos no log.

Os relatórios Markdown são documentos de execução, sem catálogo, gerador ou formato proprietário. Os IDs das specs ficam nas descrições dos testes e os métodos adicionais usam nomes descritivos. Os testes antigos foram incorporados aos respectivos apps; fixtures e expectativas obsoletas foram ajustadas aos contratos aprovados, sem alterar o código da aplicação.

O relógio dos testes que usam `ScenarioMixin` é T0 = 14/05/2030 09:00 em America/Fortaleza. O e-mail fica em locmem e o banco de desenvolvimento não recebe a massa de teste. O hasher rápido é usado somente nas fixtures dos testes.

Os funcionais executam requisições HTTP e validam respostas/persistência. Eles não executam JavaScript, seletor nativo, câmera, CSS ou modais. As screenshots anteriores foram preservadas nos relatórios como evidência histórica identificada; não são apresentadas como resultado de uma nova execução visual. Não há dependência de Playwright nem pasta de testes de navegador.
