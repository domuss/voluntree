# Relatórios de testes por app

Estrutura: `unit` e `functional` dentro dos cinco apps; o que é compartilhado fica em `core`.

## Execução de 30/11/2026 — Sprint 3

A entrega de Davi cobre doações via Pix para ONGs e acesso ao QR Code em Minhas inscrições. **21 testes Django passaram** no commit `9940135`, com 9 unitários e 12 funcionais HTTP.

Na baseline `6ac0c1f`, passaram os 31 unitários e os 117 funcionais HTTP selecionados para Arthur, Mariana e Clara. A auditoria adicional encontrou cinco divergências de aceitação e uma falha em teste legado. [Relatório da Sprint 3](sprint-3.md).

## Execução de 22/10/2026

**Base:** `efe9a17` mais as alterações de testes desta entrega. A aplicação não foi alterada. **209 testes executados: 205 passaram e 4 falharam.**

O que mudou em relação a 21/10:

- **Um teste funcional por feature.** `functional` tem 37 testes, um para cada feature implementada; a rastreabilidade feature → teste está em [features.md](features.md).
- **Os testes HTTP detalhados das specs saíram da suíte.** Eram 451 testes de negativos, limites, permissões, CSRF e variações, sem contar 55 duplicados. O código deles continua no histórico do Git (commit `3f6f705`, pasta `integration`), e o resultado de 21/10 continua nos relatórios das sprints. Os problemas que só esses testes detectavam deixaram de ser verificados automaticamente; a lista está em [Pendências observadas](#pendências-observadas).
- **Unitários de 24 para 172.** 31 vieram dos testes HTTP: são testes de formulário, constraint e modelo que não usam o cliente HTTP, e a [spec de unitários](../tests-specs/unitarios/README.md) já os classificava como unitários. Um teste legado de data passada foi unido ao caso da spec que verificava a mesma regra. Os outros 117 são novos e cobrem modelos, formulários, admin, mixins, middleware e a lógica das views chamada diretamente.
- A única falha unitária é o CPF duplicado com outra máscara. Ela já aparecia nos testes HTTP e acompanhou o teste na mudança de pasta.

### Unitários

| App | Executados | Passaram | Falharam |
| --- | ---: | ---: | ---: |
| core | 11 | 11 | 0 |
| organization | 54 | 54 | 0 |
| volunteer | 12 | 12 | 0 |
| user | 57 | 56 | 1 |
| social | 38 | 38 | 0 |
| **Total** | **172** | **171** | **1** |

### Funcionais (um por feature)

| App | Executados | Passaram | Falharam |
| --- | ---: | ---: | ---: |
| core | 3 | 3 | 0 |
| organization | 10 | 7 | 3 |
| volunteer | 3 | 3 | 0 |
| user | 8 | 8 | 0 |
| social | 13 | 13 | 0 |
| **Total** | **37** | **34** | **3** |

As 3 falhas funcionais são divergências da aplicação em relação aos CAs: evento encerrado na lista inicial, "Salvar e sair" indo para os detalhes em vez de Meus eventos e organização ausente nos cards. Evidências desta execução: [unit.log](evidencias/2026-10-22/unit.log), [functional.log](evidencias/2026-10-22/functional.log) e [todos.log](evidencias/2026-10-22/todos.log).

## Execução de 21/10/2026

**Baseline da aplicação:** `ba85bf88498f7aa6a69a8d345adbff12a840dbef`. **Execução:** 21/10/2026, America/Fortaleza. Os relatórios das sprints e os logs da raiz de `evidencias/` são desta execução. Nessa data, os testes HTTP detalhados ficavam em `functional`.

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

- [Um teste funcional por feature](features.md)
- [Sprint 1, organizado por app](sprint-1.md)
- [Sprint 2, organizado por app](sprint-2.md)
- [Sprint 3, resultados e evidências por entrega](sprint-3.md)
- [Estrutura e comandos por app](../apps/core/tests/README.md)

Os relatórios mostram o esperado, o observado, o teste e a linha do log. Todos os arquivos de `evidencias/` estão referenciados abaixo; as imagens também aparecem incorporadas nos respectivos relatórios.

### Arquivos de evidência

| Arquivo | O que registra | Onde é utilizado |
| --- | --- | --- |
| [2026-11-30/unit.log](evidencias/2026-11-30/unit.log) | 9 testes unitários de Pix e QR Code | [Sprint 3](sprint-3.md#casos-e-evidências-unitárias) |
| [2026-11-30/functional.log](evidencias/2026-11-30/functional.log) | 12 testes funcionais HTTP de Pix e QR Code | [Sprint 3](sprint-3.md#casos-e-evidências-funcionais-por-app) |
| [2026-11-30/todos.log](evidencias/2026-11-30/todos.log) | Execução conjunta dos 21 testes Django desta entrega | [Sprint 3](sprint-3.md#resultado-e-escopo) |
| [2026-11-30/navegador.log](evidencias/2026-11-30/navegador.log) | 4 verificações de cópia Pix e geração de QR Code no Chromium | [Sprint 3](sprint-3.md#casos-e-evidências-funcionais-por-app) |
| [equipe/unit.log](evidencias/2026-11-30/equipe/unit.log) | 31 métodos unitários da equipe | [Testes unitários](sprint-3.md#testes-unitários) |
| [equipe/functional.log](evidencias/2026-11-30/equipe/functional.log) | 117 métodos funcionais HTTP da equipe | [Resultado da execução](sprint-3.md#resultado-da-execução) |
| [equipe/verificacoes.log](evidencias/2026-11-30/equipe/verificacoes.log) | 12 verificações HTTP, incluindo as falhas de aceitação | [Resultado da execução](sprint-3.md#resultado-da-execução) |
| [equipe/legado.log](evidencias/2026-11-30/equipe/legado.log) | Reexecução do teste legado de exclusão de post | [Mariana Sarinho](sprint-3.md#mariana-sarinho) |
| [equipe/javascript.log](evidencias/2026-11-30/equipe/javascript.log) | Dois arquivos de teste JavaScript dos formulários de acesso | [Resultado da execução](sprint-3.md#resultado-da-execução) |
| [2026-10-22/unit.log](evidencias/2026-10-22/unit.log) | Execução de 22/10 dos 172 testes unitários | Tabela de unitários de 22/10 deste README |
| [2026-10-22/functional.log](evidencias/2026-10-22/functional.log) | Execução de 22/10 dos 37 testes funcionais, um por feature | [Testes por feature](features.md) e tabela de funcionais de 22/10 deste README |
| [2026-10-22/todos.log](evidencias/2026-10-22/todos.log) | Execução de 22/10 dos 209 testes juntos | Resultado conjunto de 22/10 deste README |
| [unit.log](evidencias/unit.log) | Execução de 21/10 dos 24 testes unitários | Resumo de unitários de 21/10 deste README |
| [functional.log](evidencias/functional.log) | Execução de 21/10 dos 538 testes funcionais, com métodos e falhas | Tabelas de casos e trechos de falha da [Sprint 1](sprint-1.md) e da [Sprint 2](sprint-2.md), com links para as linhas do log |
| [todos.log](evidencias/todos.log) | Execução de 21/10 dos 562 testes juntos | Resultado conjunto de 21/10 deste README e seção de reprodução das duas sprints |
| [confirmacao-evento-ausente.png](evidencias/confirmacao-evento-ausente.png) | Captura anterior da exclusão em página separada, onde a spec exige modal | Seção “Evidências visuais anteriores preservadas” da [Sprint 1](sprint-1.md) |
| [perfil-menu-ausente.png](evidencias/perfil-menu-ausente.png) | Captura anterior do menu sem acesso à página do perfil próprio | Seção “Evidências visuais anteriores preservadas” da [Sprint 1](sprint-1.md) |
| [layout-320.png](evidencias/layout-320.png) | Captura anterior do layout em 320 px | Seção “Evidência visual anterior preservada” da [Sprint 2](sprint-2.md) |

Os logs comprovam cada execução. As três imagens são evidências históricas identificadas nos relatórios; não representam uma nova execução visual dos testes.

## Inscrição e cancelamento estão em volunteer

| Grupo funcional | Passou | Falhou | Total |
| --- | ---: | ---: | ---: |
| InscricaoTests | 8 | 1 | 9 |
| CancelamentoTests | 9 | 0 | 9 |
| ListagemInscricoesTests | 5 | 0 | 5 |
| QRCodeTests | 1 | 7 | 8 |
| SubscriptionPersistenceTests | 2 | 0 | 2 |

[Arquivo dos testes de inscrição e cancelamento](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/volunteer/tests/functional/test_inscricoes.py). A falha da inscrição é a aceitação de evento encerrado. As sete falhas de QRCode decorrem do contrato de geração/envio explícito ainda ausente; a consulta/recarga sem envio indevido passou.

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
