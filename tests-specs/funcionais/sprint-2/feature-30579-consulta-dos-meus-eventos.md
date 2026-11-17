# Sprint 2 — Feature #30579: Consulta dos meus eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #32155 — Listagem avançada dos eventos da organização autenticada

**Fonte:** Version `Sprint 2`; status `Closed`.

**Descrição da US:** DADO que organização está na listagem dos seus eventos QUANDO usar as opções de ordenação e filtragem ENTÃO o sistema deve reordenar e filtrar os eventos listados, de acordo com a(s) entrada(s) da organização

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32625 | [front] Adicionar filtros | Sprint 2 |
| #32626 | [back] Adicionar filtragem | Sprint 2 |
| #32627 | [front] Adicionar opção de ordenação | Sprint 2 |
| #32628 | [back] Adicionar ordenação | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32220 — CA05 - Ordenar por diferentes variáveis | Variáveis: título, data, duração, vagas. | Sprint 2 | Especificado abaixo |
| #32222 — CA06 - Filtrar por diferentes variáveis | Variáveis: data, duração, aberto. | Sprint 2 | Especificado abaixo |


### SPEC-S2-US32155-CA32220 — Ordenar eventos por atributo e sentido

**Objetivo:** Ordenar eventos por atributo e sentido.

**Origem:** CA #32220. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_my_events`; métodos `GET`.

**Pré-condições e dados:** SORT: E1 = Alfa, D+2, 4h, 20 vagas; E2 = Bravo, D+1, 6h, 8 vagas; E3 = Charlie, D+3, 2h, 12 vagas. Todos futuros e da ONG Casa Amiga em Meus eventos. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem da US e selecionar atributo e sentido da variação. | A ordenação é aplicada. |
| 2 | Conferir a sequência dos três eventos. | A sequência corresponde ao esperado na variação. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Título; Crescente | E1, E2, E3 |
| V02 | Título; Decrescente | E3, E2, E1 |
| V03 | Data; Crescente | E2, E1, E3 |
| V04 | Data; Decrescente | E3, E1, E2 |
| V05 | Duração; Crescente | E3, E1, E2 |
| V06 | Duração; Decrescente | E2, E1, E3 |
| V07 | Total de vagas; Crescente | E2, E3, E1 |
| V08 | Total de vagas; Decrescente | E1, E3, E2 |

**Regra/limite:** Dados deliberadamente não correlacionados: ordenar pelo atributo errado deve falhar. Empates são comparados por grupos; a fonte não exige desempate específico.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

### SPEC-S2-US32155-CA32222 — Filtrar eventos por data, duração e situação

**Objetivo:** Filtrar eventos por data, duração e situação.

**Origem:** CA #32222. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_my_events`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; E1 futuro em D+7 com 2h; E2 futuro em D+8 com 4h; E3 encerrado em D−2 com 6h. Em Meus eventos, pertencem à ONG autenticada. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem da US e aplicar somente o filtro da variação. | O filtro é aplicado sem erro. |
| 2 | Comparar os eventos apresentados com o resultado da variação. | Apenas os eventos correspondentes são exibidos. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Data = D+7 | E1 |
| V02 | Duração mínima = 4h | E2 e E3 |
| V03 | Duração máxima = 2h | E1 |
| V04 | Aberto = sim | E1 e E2 |
| V05 | Aberto = não | E3 |
| V06 | Data = D+30 | Mensagem de ausência de eventos |

**Regra/limite:** D10/D11: o estado aberto é definido pelo término. Usar open=true para abertos, open=false para encerrados e open vazio para todos explicitamente; combinar filtros de atributos diferentes por AND.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).
