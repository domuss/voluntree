# Sprint 2 — Feature #30579: Consulta dos meus eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32155 — Listagem avançada dos eventos da organização autenticada

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Normal`.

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

**Origem:** CA #32220. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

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

### SPEC-S2-US32155-CA32222 — Filtrar eventos por data, duração e situação

**Objetivo:** Filtrar eventos por data, duração e situação.

**Origem:** CA #32222. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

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
