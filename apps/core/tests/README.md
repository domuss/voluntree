# Testes por app

Cada app tem somente duas pastas de testes:

```text
apps/
  core/tests/         # configuração, navegação e permissões gerais
    unit/test_geral.py
    functional/test_geral.py
  organization/tests/
    unit/test_eventos.py
    functional/test_eventos.py
  volunteer/tests/
    unit/test_volunteer.py
    functional/test_inscricoes.py
  user/tests/
    unit/test_forms.py
    functional/test_contas.py
  social/tests/
    unit/test_forms.py
    functional/test_posts.py
```

`unit` usa `SimpleTestCase`, com banco e relógio isolados quando a regra depende deles. As verificações locais de configuração ficam em `core/unit`. `functional` usa `TestCase` e o banco temporário do Django; inclui formulários completos, constraints, rotas, sessão, permissões, CSRF e persistência. Não há uma terceira categoria de testes.

Os dados e o relógio compartilhados ficam no próprio `apps/core/tests/__init__.py`. O decorador `case` só coloca o ID e a variação da spec na descrição exibida pelo unittest; não registra, seleciona ou executa testes.

## Execução global

O runner padrão do Django já executa os cinco apps juntos. As tags permitem escolher as duas categorias sem criar outro runner ou uma suíte que duplique testes:

```bash
# Todos os unitários
.venv/bin/python manage.py test apps --tag=unit --verbosity 2

# Todos os funcionais
.venv/bin/python manage.py test apps --tag=functional --verbosity 2

# Unitários e funcionais juntos
.venv/bin/python manage.py test apps --verbosity 2
```

Os três comandos retornam código diferente de zero enquanto existirem falhas da aplicação registradas nos testes. Teste com falha não significa ausência de automação: significa que o resultado observado divergiu do esperado.

## Execução por app ou funcionalidade

```bash
.venv/bin/python manage.py test apps.volunteer.tests
.venv/bin/python manage.py test apps.organization.tests --tag=functional
.venv/bin/python manage.py test apps.user.tests --tag=unit

# Inscrição e cancelamento estão no app volunteer
.venv/bin/python manage.py test apps.volunteer.tests.functional.test_inscricoes.InscricaoTests
.venv/bin/python manage.py test apps.volunteer.tests.functional.test_inscricoes.CancelamentoTests
```

A suíte de `volunteer` também cobre listagem/paginação/isolamento das inscrições, IDs de outro usuário enviados no corpo, falta de inscrição, repetição do cancelamento, métodos HTTP, CSRF, autenticação, QRCode e unicidade no banco.

## Evidências e limites

Os [relatórios](../../../reports/README.md) usam os logs de execução do Django. Para atualizar as evidências, execute:

```bash
.venv/bin/python manage.py test apps --tag=unit --verbosity 2 > reports/evidencias/unit.log 2>&1
.venv/bin/python manage.py test apps --tag=functional --verbosity 2 > reports/evidencias/functional.log 2>&1
.venv/bin/python manage.py test apps --verbosity 2 > reports/evidencias/todos.log 2>&1
```

Os relatórios Markdown são documentos de execução, sem catálogo, gerador ou formato proprietário. Os IDs das specs ficam nas descrições dos testes e os métodos adicionais usam nomes descritivos. Os testes antigos foram incorporados aos respectivos apps; fixtures e expectativas obsoletas foram ajustadas aos contratos aprovados, sem alterar o código da aplicação.

O relógio dos testes funcionais é T0 = 14/05/2030 09:00 em America/Fortaleza. O e-mail fica em locmem e o banco de desenvolvimento não recebe a massa de teste. O hasher rápido é usado somente nas fixtures dos testes.

Os funcionais executam requisições HTTP e validam respostas/persistência. Eles não executam JavaScript, seletor nativo, câmera, CSS ou modais. As screenshots anteriores foram preservadas nos relatórios como evidência histórica identificada; não são apresentadas como resultado de uma nova execução visual. Não há dependência de Playwright nem pasta de testes de navegador.
