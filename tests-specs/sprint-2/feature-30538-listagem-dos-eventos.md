# Sprint 2 — Feature #30538: Listagem dos eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31126 — Listagem de eventos com filtragem e ordenação

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `High`.

**Descrição da US:** DADO que o usuário está na listagem geral dos eventos QUANDO usar as opções de ordenação e filtragem ENTÃO o sistema deve reordenar e filtrar os eventos listados, de acordo com a(s) entrada(s) do usuário

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32666 | [front] Adicionar botão de ordenação | Sprint 2 |
| #32667 | [front] Adicionar opção de filtro | Sprint 2 |
| #32668 | [back] Adicionar ordenação | Sprint 2 |
| #32669 | [back] Adicionar filtragem | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32221 — CA05 - Ordenar por diferentes variáveis | Variáveis: título, data, total de vagas e duração. | Sprint 2 | Especificado abaixo |
| #32223 — CA06 - Filtrar por diferentes variáveis | Variáveis: duração, data, evento aberto. | Sprint 2 | Especificado abaixo |


### SPEC-S2-US31126-CA32221 — Ordenar eventos por atributo e sentido

**Objetivo:** Ordenar eventos por atributo e sentido.

**Origem:** CA #32221. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; E1 = Ação, D+1, 2h, 5 vagas; E2 = Mutirão, D+2, 4h, 10 vagas; E3 = Visita, D+3, 6h, 15 vagas. Em Meus eventos, os três pertencem à ONG autenticada. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem da US e selecionar atributo e sentido da variação. | A ordenação é aplicada. |
| 2 | Conferir a sequência dos três eventos. | A sequência corresponde ao esperado na variação. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Título; Crescente | E1, E2, E3 |
| V02 | Título; Decrescente | E3, E2, E1 |
| V03 | Data; Crescente | E1, E2, E3 |
| V04 | Data; Decrescente | E3, E2, E1 |
| V05 | Duração; Crescente | E1, E2, E3 |
| V06 | Duração; Decrescente | E3, E2, E1 |
| V07 | Total de vagas; Crescente | E1, E2, E3 |
| V08 | Total de vagas; Decrescente | E3, E2, E1 |

### SPEC-S2-US31126-CA32223 — Filtrar eventos por data, duração e situação

**Objetivo:** Filtrar eventos por data, duração e situação.

**Origem:** CA #32223. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Usuário autenticado; E1 futuro em D+7 com 2h; E2 futuro em D+8 com 4h; E3 encerrado em D−2 com 6h. Em Meus eventos, pertencem à ONG autenticada. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem da US e aplicar somente o filtro da variação. | O filtro é aplicado sem erro. |
| 2 | Comparar os eventos apresentados com o resultado da variação. | Apenas os eventos correspondentes são exibidos. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Data = D+7 | E1 |
| V02 | Duração mínima = 4h | E2 e E3 |
| V03 | Duração máxima = 2h | E1 |
| V04 | Aberto = sim | E1 e E2 |
| V05 | Aberto = não | E3 |
| V06 | Data = D+30 | Mensagem de ausência de eventos |

**Observação:** As fontes listam os atributos, sem detalhar todos os operadores de data. Os operadores acima são dados de teste propostos; ampliar a matriz após definição de intervalos e combinações.
