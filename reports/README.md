# Relatórios de testes por app

**Baseline da aplicação:** `ba85bf88498f7aa6a69a8d345adbff12a840dbef`. **Execução:** 21/10/2026, America/Fortaleza. Estrutura: somente `unit` e `functional` dentro dos cinco apps; o que é compartilhado fica em `core`.

## Resultado atual

**562 testes executados: 505 passaram e 57 falharam.**

### Unitários

| App | Executados | Passaram | Falharam |
| --- | ---: | ---: | ---: |
| core | 5 | 5 | 0 |
| organization | 4 | 4 | 0 |
| volunteer | 3 | 3 | 0 |
| user | 4 | 4 | 0 |
| social | 8 | 8 | 0 |
| **Total** | **24** | **24** | **0** |

### Funcionais

| App | Executados | Passaram | Falharam |
| --- | ---: | ---: | ---: |
| core | 135 | 113 | 22 |
| organization | 142 | 117 | 25 |
| volunteer | 33 | 25 | 8 |
| user | 82 | 80 | 2 |
| social | 146 | 146 | 0 |
| **Total** | **538** | **481** | **57** |

**Execução conjunta:** 562 testes, 505 passaram e 57 falharam; zero erros de importação/fixture, zero skips e zero bloqueios de ambiente. As falhas representam comportamentos da aplicação em desacordo com as specs; não foram escondidas com expectedFailure.

Os testes anteriores foram migrados para seus apps e as fixtures desatualizadas foram corrigidas, mantendo os contratos aprovados. Houve reclassificação das verificações com banco para functional. Não há uma terceira categoria de componente ou de navegador. As contagens anteriores não devem ser somadas às desta execução.

## Relatórios e evidências

- [Sprint 1, organizado por app](sprint-1.md)
- [Sprint 2, organizado por app](sprint-2.md)
- [Estrutura e comandos por app](../apps/core/tests/README.md)

Os relatórios mostram o esperado, o observado, o teste e a linha do log. Todos os arquivos de `evidencias/` estão referenciados abaixo; as imagens também aparecem incorporadas nos respectivos relatórios.

### Arquivos de evidência

| Arquivo | O que registra | Onde é utilizado |
| --- | --- | --- |
| [unit.log](evidencias/unit.log) | Execução atual dos 24 testes unitários | Resumo de unitários deste README |
| [functional.log](evidencias/functional.log) | Execução atual dos 538 testes funcionais, com métodos e falhas | Tabelas de casos e trechos de falha da [Sprint 1](sprint-1.md) e da [Sprint 2](sprint-2.md), com links para as linhas do log |
| [todos.log](evidencias/todos.log) | Execução atual dos 562 testes juntos | Resultado conjunto deste README e seção de reprodução das duas sprints |
| [confirmacao-evento-ausente.png](evidencias/confirmacao-evento-ausente.png) | Captura anterior da exclusão em página separada, onde a spec exige modal | Seção “Evidências visuais anteriores preservadas” da [Sprint 1](sprint-1.md) |
| [perfil-menu-ausente.png](evidencias/perfil-menu-ausente.png) | Captura anterior do menu sem acesso à página do perfil próprio | Seção “Evidências visuais anteriores preservadas” da [Sprint 1](sprint-1.md) |
| [layout-320.png](evidencias/layout-320.png) | Captura anterior do layout em 320 px | Seção “Evidência visual anterior preservada” da [Sprint 2](sprint-2.md) |

Os logs comprovam a execução atual. As três imagens são evidências históricas identificadas nos relatórios; não representam uma nova execução visual dos testes.

## Inscrição e cancelamento estão em volunteer

| Grupo funcional | Passou | Falhou | Total |
| --- | ---: | ---: | ---: |
| InscricaoTests | 8 | 1 | 9 |
| CancelamentoTests | 9 | 0 | 9 |
| ListagemInscricoesTests | 5 | 0 | 5 |
| QRCodeTests | 1 | 7 | 8 |
| SubscriptionPersistenceTests | 2 | 0 | 2 |

[Arquivo dos testes de inscrição e cancelamento](../apps/volunteer/tests/functional/test_inscricoes.py). A falha da inscrição é a aceitação de evento encerrado. As sete falhas de QRCode decorrem do contrato de geração/envio explícito ainda ausente; a consulta/recarga sem envio indevido passou.

## Pendências observadas

As principais falhas são: CPF duplicado com outra máscara; lista inicial exibindo encerrados; divergência de estado temporal; inscrição em evento encerrado; redirecionamento ao criar evento; exclusão com inscritos produzindo erro interno; perda de organizadora ao editar; organização atual na seleção; presença ausente nos detalhes; janela de credenciamento e preservação do primeiro horário; parâmetros inválidos; nome da organização nos cards; perfil indevido em Meus eventos; destino do login administrativo; CSRF de DELETE com token ausente; geração/envio explícito de QRCode.

Requisitos de interface não executados pelo Client são sinalizados nos relatórios, incluindo as quatro jornadas visuais. A referência de consulta de curtidas permanece sem sprint. A aplicação não recebeu correções nesta reorganização.

## Comandos globais padrão

```bash
.venv/bin/python manage.py test apps --tag=unit
.venv/bin/python manage.py test apps --tag=functional
.venv/bin/python manage.py test apps
```

O próprio Django agrega os testes; não há catálogo, runner, gerador de relatório ou arquivo de suíte global personalizado. Os relatórios Markdown e os logs são os artefatos da execução.
