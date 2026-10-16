# Sprint 1 — Feature #30538: Listagem dos eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31125 — Listagem básica de eventos

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** DADO que o usuário esteja autenticado no sistema QUANDO acessar a página de listagem de eventos ENTÃO o sistema deve apresentar os eventos ativos disponíveis, exibindo as informações básicas de cada evento e permitindo que o usuário selecione um evento para consultar seus detalhes.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31558 | [front] Criar tela de listagem básica de eventos | Sprint 1 |
| #31561 | [back] Criar rota para listar eventos | Sprint 1 |
| #31562 | [back] Criar consulta de eventos | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31563 — CA01 - Exibir os eventos ativos | O sistema deve apresentar uma lista contendo somente os eventos ativos e disponíveis para visualização. | Sprint 1 | Especificado abaixo |
| #31564 — CA02 - Apresentar as informações básicas do evento | Cada item da listagem deve exibir, no mínimo, o nome do evento, a data, o local e a organização responsável. | Sprint 1 | Especificado abaixo |
| #31565 — CA03 - Permitir acesso aos detalhes do evento | Ao selecionar um evento da listagem, o usuário deve ser direcionado para a página de consulta dos dados específicos daquele evento. | Sprint 1 | Especificado abaixo |
| #31566 — CA04 - Informar quando não houver eventos | Caso nenhum evento ativo esteja disponível, o sistema deve exibir uma mensagem informativa ao usuário. | Sprint 1 | Especificado abaixo |


### TC-S1-US31125-CA31563 — Listar somente eventos ativos

**Objetivo:** Listar somente eventos ativos.

**Origem:** CA #31563. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; evento Mutirão ativo e Arquivado encerrado, segundo o estado funcional acordado. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem geral de eventos. | A listagem é carregada. |
| 2 | Conferir a presença dos dois eventos. | Mutirão é exibido; Arquivado não é exibido. |

**Observação:** As fontes não definem precisamente o limite temporal de ativo; acordar essa regra para testar a fronteira de data/duração.

### TC-S1-US31125-CA31564 — Exibir informações básicas do evento

**Objetivo:** Exibir informações básicas do evento.

**Origem:** CA #31564. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; Mutirão da ONG Casa Amiga, data D+7 às 09:00, local Praça Central; no contexto Meus eventos, autenticar a própria ONG. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem de eventos correspondente à US. | Mutirão é apresentado. |
| 2 | Conferir nome, data, local e organização responsável. | Os valores correspondem a Mutirão, D+7, Praça Central e Casa Amiga. |

### TC-S1-US31125-CA31565 — Acessar os detalhes pela listagem

**Objetivo:** Acessar os detalhes pela listagem.

**Origem:** CA #31565. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; Mutirão listado; para Meus eventos, ONG organizadora autenticada. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Selecionar Mutirão na listagem correspondente à US. | A página de detalhes de Mutirão é aberta. |
| 2 | Conferir a identidade do evento consultado. | Os dados pertencem ao evento selecionado. |

### TC-S1-US31125-CA31566 — Informar listagem de eventos vazia

**Objetivo:** Informar listagem de eventos vazia.

**Origem:** CA #31566. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; sem eventos no conjunto consultado; para Meus eventos, ONG sem eventos próprios. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem correspondente à US. | A página é carregada sem erro. |
| 2 | Conferir o estado vazio. | Há mensagem informativa de ausência de eventos. |
