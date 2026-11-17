# Sprint 1 — Feature #30540: Consulta dos dados de um evento específico

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31124 — Consulta dos dados de um evento específico

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** DADO que o usuário esteja autenticado e existam eventos disponíveis para consulta QUANDO selecionar um evento na listagem para visualizar seus detalhes ENTÃO o sistema deve exibir as informações completas do evento selecionado, incluindo nome, descrição, data, horário, local e quantidade de vagas.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31598 | [front] Criar tela de detalhes do evento | Sprint 1 |
| #31599 | [back] Criar rota para consultar evento por slug | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31604 — CA01 - Exibir informações completas do evento | O sistema deve apresentar nome, descrição, data, horário, local e quantidade de vagas do evento selecionado. | Sprint 1 | Especificado abaixo |
| #31606 — CA02 - Identificar a disponibilidade do evento | O sistema deve informar se o evento possui vagas disponíveis e se está aberto para inscrições. | Sprint 1 | Especificado abaixo |
| #31607 — CA03 - Informar evento não encontrado | Ao consultar um evento inexistente ou indisponível, o sistema deve exibir uma mensagem clara e não apresentar dados incorretos. | Sprint 1 | Especificado abaixo |
| #31608 — CA04 - Permitir retorno à listagem de eventos | A tela de detalhes deve oferecer uma ação para retornar à listagem de eventos sem perder o fluxo de navegação. | Sprint 1 | Especificado abaixo |


### TC-S1-US31124-CA31604 — Exibir informações completas do evento

**Objetivo:** Exibir informações completas do evento.

**Origem:** CA #31604. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:event_details`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; Mutirão, descrição Limpeza da praça, D+7 às 09:00, Praça Central, 10 vagas. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir os detalhes de Mutirão. | A consulta do evento é apresentada. |
| 2 | Conferir nome, descrição, data, horário, local e vagas. | Todos os campos correspondem aos dados preparados. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_detalhes).

### SPEC-S1-US31124-CA31606 — Apresentar disponibilidade de inscrição

**Objetivo:** Apresentar disponibilidade de inscrição.

**Origem:** CA #31606. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:event_details`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; preparar separadamente cada estado da tabela. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir os detalhes do evento no estado da variação. | As informações de disponibilidade são exibidas. |
| 2 | Comparar vagas e indicação de inscrições com o estado preparado. | A indicação coincide com o resultado da variação. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento futuro; 10 vagas; 2 inscritos | 8 vagas disponíveis; inscrições abertas |
| V02 | Evento futuro; 2 vagas; 2 inscritos | 0 vagas; indisponível para novas inscrições |
| V03 | Evento encerrado | Evento identificado como encerrado; inscrições não abertas |

**Regra/limite:** D10: a disponibilidade temporal usa o término, com intervalo de inscrição até antes desse instante; a quantidade disponível é spots − inscrições.

A [especificação unitária](../../unitarios/README.md) verifica `remaining_spots` nas variações V01/V02. V03 verifica o estado temporal somente por HTTP e navegador, pois essa regra ainda está nas views.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_detalhes).

### TC-S1-US31124-CA31607 — Informar evento não encontrado

**Objetivo:** Informar evento não encontrado.

**Origem:** CA #31607. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:event_details`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; slug evento-inexistente não cadastrado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar diretamente os detalhes do slug inexistente. | A consulta informa que o evento não foi encontrado. |
| 2 | Conferir a resposta. | Não são exibidos dados de outro evento nem erro interno. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_detalhes).

### TC-S1-US31124-CA31608 — Retornar dos detalhes à listagem

**Objetivo:** Retornar dos detalhes à listagem.

**Origem:** CA #31608. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:event_details`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado na página de detalhes de Mutirão. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar a opção de voltar à listagem. | A listagem de eventos é aberta. |
| 2 | Selecionar novamente Mutirão. | O fluxo de consulta continua disponível. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_detalhes).
