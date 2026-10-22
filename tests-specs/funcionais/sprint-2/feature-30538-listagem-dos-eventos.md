# Sprint 2 — Feature #30538: Listagem dos eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31126 — Listagem de eventos com filtragem e ordenação

**Fonte:** Version `Sprint 2`; status `Closed`.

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

**Origem:** CA #32221. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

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

### SPEC-S2-US31126-CA32223 — Filtrar eventos por data, duração e situação

**Objetivo:** Filtrar eventos por data, duração e situação.

**Origem:** CA #32223. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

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

## Complementos da revisão de 21/10/2026

### TC-S2-MEL33366-home-eventos — Abrir eventos ao acessar a home

**Objetivo:** Abrir eventos ao acessar a home.

**Origem:** Melhoria #33366. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `core:home`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; evento aberto cadastrado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar a rota core:home (/). | O fluxo chega à listagem de eventos, aceitando o redirecionamento 302 da home. |
| 2 | Conferir o destino final e o evento. | Resposta final 200 na listagem e evento aberto exibido; não aparece a antiga página vazia. |

**Regra/limite:** Confirmação da melhoria Closed. Nos testes HTTP, seguir e verificar a cadeia de redirecionamentos; não exigir 200 na primeira resposta de /.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.

### SPEC-S2-MEL33367-paginacao — Navegar por páginas preservando consulta

**Objetivo:** Navegar por páginas preservando consulta.

**Origem:** Melhoria #33367. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

**Pré-condições e dados:** PAGE: 53 eventos abertos e ordenáveis; aplicar busca termo comum, filtro de duração e ordenação decrescente antes de paginar. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Executar a ação da variação na listagem geral ou Meus eventos. | A página solicitada é apresentada com no máximo 4 eventos. |
| 2 | Conferir parâmetros, página atual e IDs exibidos. | Busca, filtros e ordenação continuam aplicados; não há repetição/omissão causada por perder parâmetros. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Próxima, da página 1 para 2 | Página 2; 4 registros |
| V02 | Anterior, da página 2 para 1 | Página 1; 4 registros |
| V03 | Última, da página 1 para 14 | Página 14; 1 registro |
| V04 | Primeira, da página 14 para 1 | Página 1; 4 registros |
| V05 | Ir para página 7 | Página 7; indicação atual e 4 registros |

**Regra/limite:** D14: 4 por página, primeira/anterior/próxima/última e salto. Em 320 px aceitar controles de borda ocultos pelo layout responsivo, mantendo anterior/próxima e salto; exercitar bordas em 1440 px.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.

### SPEC-S2-BUG33369-listagem-responsiva — Impedir sobreposição de local e vagas

**Objetivo:** Impedir sobreposição de local e vagas.

**Origem:** Bug #33369. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

**Pré-condições e dados:** LAYOUT: evento com local de 150 caracteres, título de 100 e 999999 vagas; CSS real carregado; fonte do navegador estabilizada. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem na dimensão da variação. | O cartão apresenta os campos de local e vagas. |
| 2 | Comparar as caixas visíveis e interagir com os campos. | Local e vagas não se sobrepõem; os valores continuam acessíveis, aceitando truncamento com título/tooltip do texto completo. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | 320 × 568 | Sem sobreposição |
| V02 | 768 × 1024 | Sem sobreposição |
| V03 | 1440 × 900 | Sem sobreposição |

**Regra/limite:** Teste de navegador obrigatório: inspecionar interseção dos retângulos dos valores, guardar captura. Verificar apenas o HTML não confirma a correção.

**Automação:** Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.

### SPEC-S2-US31126-fronteira-temporal — Classificar abertura na fronteira do término

**Objetivo:** Classificar abertura na fronteira do término.

**Origem:** Decisão/US/tarefa #31126. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

**Pré-condições e dados:** TIME: evento começa em T0−1h e dura 2h; consultar também detalhes e Meus eventos. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Fixar o relógio no instante da variação e consultar estado. | Estado temporal é o mesmo na lista, nos detalhes e no filtro. |
| 2 | Conferir a possibilidade de inscrição. | Inscrição só fica disponível enquanto aberto e com vaga. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | 1 segundo antes do término | Aberto |
| V02 | Exatamente no término | Encerrado |
| V03 | 1 segundo após término | Encerrado |

**Regra/limite:** D10/D11; usar relógio controlado, sem sleeps e sem comparar eventos com duração ignorada.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).

### SPEC-S2-US31126-parametros-invalidos — Tratar parâmetros inválidos de consulta

**Objetivo:** Tratar parâmetros inválidos de consulta.

**Origem:** Decisão/US/tarefa #31126. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:list_events`; métodos `GET`.

**Pré-condições e dados:** Usuário autenticado; SORT preparado; requisição direta à listagem com um parâmetro inválido por tentativa. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a consulta da variação. | A resposta corresponde ao comportamento explícito da variação, sem erro interno. |
| 2 | Conferir registros e persistência. | Nenhum dado foi alterado; somente o campo de ordenação desconhecido usa o fallback previsto. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | event_date_e=nao-e-data | 400 |
| V02 | duration_gte=abc | 400 |
| V03 | duration_lte=-1 | 400 |
| V04 | order_by=desconhecido | 200; ordenar por título crescente |
| V05 | order=xyz | 400 |

**Regra/limite:** Convenção técnica de entradas HTTP: rejeitar tipos/operadores inválidos com 400; campo de ordenação desconhecido usa o fallback já existente. Não testar mensagem interna de exceção.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_listagem).
