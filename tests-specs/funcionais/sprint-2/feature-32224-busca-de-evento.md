# Sprint 2 — Feature #32224: Busca de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #32225 — Busca de evento

**Fonte:** Version `Sprint 2`; status `Closed`.

**Descrição da US:** DADO que usuário está em qualquer página do sistema que usa o layout padrão QUANDO inserir um texto na barra de busca e confirmar a busca ENTÃO o sistema deve redirecionar usuário para listagem de eventos e exibir que tenham título ou descrição compatíveis com a busca

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32675 | [front] Adicionar campo de busca ao template base | Sprint 2 |
| #32676 | [back] Adicionar lógica de busca | Sprint 2 |
| #33372 | [back] Adicionar descrição à busca | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32672 — CA01 - Usuário deve poder inserir um texto num campo de busca | — | Sprint 2 | Especificado abaixo |
| #32673 — CA02 - A busca deve procurar no título e na descrição do evento | — | Sprint 2 | Especificado abaixo |


### TC-S2-US32225-CA32672 — Pesquisar evento pelo campo de busca

**Objetivo:** Pesquisar evento pelo campo de busca.

**Origem:** CA #32672. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado em página com layout padrão; Mutirão cadastrado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Preencher Mutirão no campo de busca e confirmar. | O usuário é direcionado à listagem de eventos com a busca aplicada. |
| 2 | Conferir os resultados. | O evento Mutirão é apresentado. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

### SPEC-S2-US32225-CA32673 — Buscar correspondência no título ou na descrição

**Objetivo:** Buscar correspondência no título ou na descrição.

**Origem:** CA #32673. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; E1 título Mutirão verde, descrição Limpeza; E2 título Ação social, descrição Projeto verde; E3 título Visita, descrição Apoio. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Buscar o texto da variação pelo campo do layout padrão. | A listagem de resultados é aberta. |
| 2 | Comparar os eventos retornados. | O conjunto corresponde ao esperado na variação. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Mutirão | E1, por título |
| V02 | Projeto | E2, por descrição |
| V03 | verde | E1 e E2 |
| V04 | inexistente-xyz | Nenhum resultado e mensagem informativa |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).
