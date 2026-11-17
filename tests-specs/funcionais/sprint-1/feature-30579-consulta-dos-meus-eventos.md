# Sprint 1 — Feature #30579: Consulta dos meus eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31133 — Listagem básica dos eventos da organização autenticada

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32164 | [front] Criar template de listagem dos eventos para organização | Sprint 1 |
| #32165 | [back] Criar view de listagem dos eventos para organização | Sprint 1 |
| #32198 | [front] Adicionar links ao sidebar com aninhamento e verificação de tipo de usuário | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32216 — CA01 - Exibir eventos que pertencem a organização autenticada | — | Sprint 1 | Especificado abaixo |
| #32217 — CA02 - Apresentar informações básicas do evento | — | Sprint 1 | Especificado abaixo |
| #32218 — CA03 - Permitir acesso aos detalhes do evento | — | Sprint 1 | Especificado abaixo |
| #32219 — CA04 - Informar quando não houver eventos | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31133-CA32216 — Listar somente os eventos da organização autenticada

**Objetivo:** Listar somente os eventos da organização autenticada.

**Origem:** CA #32216. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_my_events`; métodos `GET`.

**Pré-condições e dados:** ONG Casa Amiga autenticada; Mutirão vinculado a ela e Campanha vinculado somente à ONG Vizinha. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Meus eventos. | A listagem da organização é carregada. |
| 2 | Conferir os eventos retornados. | Mutirão aparece; Campanha não aparece. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

### TC-S1-US31133-CA32217 — Exibir informações básicas do evento

**Objetivo:** Exibir informações básicas do evento.

**Origem:** CA #32217. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_my_events`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; Mutirão da ONG Casa Amiga, data D+7 às 09:00, local Praça Central; no contexto Meus eventos, autenticar a própria ONG. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem de eventos correspondente à US. | Mutirão é apresentado. |
| 2 | Conferir nome, data, local e organização responsável. | Os valores correspondem a Mutirão, D+7, Praça Central e Casa Amiga. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

### TC-S1-US31133-CA32218 — Acessar os detalhes pela listagem

**Objetivo:** Acessar os detalhes pela listagem.

**Origem:** CA #32218. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_my_events`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; Mutirão listado; para Meus eventos, ONG organizadora autenticada. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Selecionar Mutirão na listagem correspondente à US. | A página de detalhes de Mutirão é aberta. |
| 2 | Conferir a identidade do evento consultado. | Os dados pertencem ao evento selecionado. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

### TC-S1-US31133-CA32219 — Informar listagem de eventos vazia

**Objetivo:** Informar listagem de eventos vazia.

**Origem:** CA #32219. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_my_events`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; sem eventos no conjunto consultado; para Meus eventos, ONG sem eventos próprios. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem correspondente à US. | A página é carregada sem erro. |
| 2 | Conferir o estado vazio. | Há mensagem informativa de ausência de eventos. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).
