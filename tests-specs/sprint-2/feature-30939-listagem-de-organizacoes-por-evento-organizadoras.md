# Sprint 2 — Feature #30939: Listagem de organizações por evento (organizadoras)

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31098 — Listagem básica de organizadores por evento

**Fonte:** Version `Sprint 2`; status `New`; prioridade `Normal`.

**Descrição da US:** **DADO** que o usuário esteja visualizando um evento **QUANDO** acessar as informações de organizações responsáveis **ENTÃO** o sistema deverá exibir a listagem básica das organizações vinculadas ao evento.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32490 | [back] Criar consulta das organizações vinculadas ao evento | Sprint 2 |
| #32491 | [front] Criar componente de listagem das organizações | Sprint 2 |
| #32492 | Integrar front-end e back-end | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32493 — CA01 — A consulta deve exibir somente organizações responsáveis pelo evento selecionado | — | Sprint 2 | Especificado abaixo |
| #32494 — CA02 — Cada organização deve ser identificada pelo nome | — | Sprint 2 | Especificado abaixo |
| #32495 — CA03 — Organizações não vinculadas ao evento não devem aparecer na listagem | — | Sprint 2 | Especificado abaixo |
| #32496 — CA04 — Caso nenhuma organização seja encontrada, deve ser apresentada uma mensagem informativa. | — | Sprint 2 | Especificado abaixo |


### TC-S2-US31098-CA32493 — Isolar organizações pelo evento selecionado

**Objetivo:** Isolar organizações pelo evento selecionado.

**Origem:** CA #32493. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; Casa Amiga organiza Mutirão; ONG Vizinha organiza somente Campanha. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar as organizações de Mutirão. | A consulta do evento é apresentada. |
| 2 | Conferir as organizações retornadas. | Casa Amiga aparece; ONG Vizinha não aparece. |

### TC-S2-US31098-CA32494 — Identificar organização pelo nome

**Objetivo:** Identificar organização pelo nome.

**Origem:** CA #32494. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; Casa Amiga vinculada a Mutirão. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar as organizações de Mutirão. | As organizações responsáveis são listadas. |
| 2 | Conferir a identificação de Casa Amiga. | O nome da organização é exibido corretamente. |

### TC-S2-US31098-CA32495 — Isolar organizações pelo evento selecionado

**Objetivo:** Isolar organizações pelo evento selecionado.

**Origem:** CA #32495. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; Casa Amiga organiza Mutirão; ONG Vizinha organiza somente Campanha. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar as organizações de Mutirão. | A consulta do evento é apresentada. |
| 2 | Conferir as organizações retornadas. | Casa Amiga aparece; ONG Vizinha não aparece. |

### TC-S2-US31098-CA32496 — Informar evento sem organização vinculada

**Objetivo:** Informar evento sem organização vinculada.

**Origem:** CA #32496. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; evento sem organizadoras preparado em fixture isolada. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar as organizações do evento. | A consulta é carregada sem erro. |
| 2 | Conferir a área de organizações. | Há mensagem informativa de ausência de organizações vinculadas. |
