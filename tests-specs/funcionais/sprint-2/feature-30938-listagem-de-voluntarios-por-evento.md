# Sprint 2 — Feature #30938: Listagem de voluntários por evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31094 — Listagem básica de voluntários por evento

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** **DADO** que a organização esteja autenticada e acesse um evento **QUANDO** acessar a opção de visualizar os voluntários do evento **ENTÃO** o sistema deverá exibir a listagem básica dos voluntários vinculados ao eve

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32481 | [back] Implementar consulta dos voluntários vinculados ao evento | Sprint 2 |
| #32482 | [front] Criar tela/componente da listagem de voluntários | Sprint 2 |
| #32483 | Integrar listagem do front-end com o back-end | Sprint 2 |
| #32484 | Implementar estado de lista vazia | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32486 — CA01 — A listagem deve exibir somente voluntários vinculados ao evento selecionado | — | Sprint 2 | Especificado abaixo |
| #32487 — CA02 — Cada voluntário deve ser identificado pelo seu nome na listagem | — | Sprint 2 | Especificado abaixo |
| #32488 — CA03 — Não devem ser exibidos voluntários pertencentes a outros eventos | — | Sprint 2 | Especificado abaixo |
| #32489 — CA04 — Caso o evento não possua voluntários vinculados, deve ser exibida uma mensagem informando que não existem voluntários para o evento. | — | Sprint 2 | Especificado abaixo |


### TC-S2-US31094-CA32487 — Identificar voluntário pelo nome

**Objetivo:** Identificar voluntário pelo nome.

**Origem:** CA #32487. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30938. **US:** #31094.

**Contrato HTTP:** `event:event_volunteers`; métodos `GET`.

**Pré-condições e dados:** ONG autenticada; Clara Almeida inscrita em Mutirão. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir os voluntários de Mutirão. | A lista é carregada. |
| 2 | Conferir a identificação de Clara. | O nome Clara Almeida é exibido para o voluntário correspondente. |

**Regra/limite:**

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#participantes).

### TC-S2-US31094-CA32489 — Informar evento sem voluntários

**Objetivo:** Informar evento sem voluntários.

**Origem:** CA #32489. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30938. **US:** #31094.

**Contrato HTTP:** `event:event_volunteers`; métodos `GET`.

**Pré-condições e dados:** ONG autenticada; Mutirão sem voluntários vinculados. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a lista de voluntários de Mutirão. | A página é apresentada sem erro. |
| 2 | Conferir a área de participantes. | Há mensagem informando que não existem voluntários para o evento. |

**Regra/limite:**

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#participantes).

### TC-S2-US31094-isolamento-voluntarios — Isolar voluntários pelo evento selecionado

**Objetivo:** Isolar voluntários pelo evento selecionado.

**Origem:** CAs #32486, #32488. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30938. **US:** #31094.

**Contrato HTTP:** `event:event_volunteers`; métodos `GET`.

**Pré-condições e dados:** ONG autenticada; Clara inscrita em Mutirão, João inscrito somente em Campanha. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a lista de voluntários de Mutirão. | A lista do evento selecionado é apresentada. |
| 2 | Conferir os voluntários retornados. | Clara aparece; João não aparece. |

**Regra/limite:**  Cobertura consolidada de critérios com o mesmo procedimento, sem duplicar métodos de teste.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#participantes).
