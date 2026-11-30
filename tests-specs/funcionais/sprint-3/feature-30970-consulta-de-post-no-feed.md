# Sprint 3 — Feature #30970: Consulta de Post no Feed

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#mariana-sarinho)

**Classificação:** especificação funcional de aceitação. **Responsável:** Mariana Sarinho. **Fonte:** export do OpenProject de 30/11/2026, pp. 2 e 11–12.

## US #31104 — Listagem com busca e ordenação no Feed

**Estado no OpenProject:** `New`; tarefas em `Closed`. **Tarefas:** #35071, #35072.

### SPEC-S3-US31104-busca — Buscar posts visíveis e limpar a busca

**Objetivo:** Buscar posts visíveis e limpar a busca.

**Origem:** US #31104 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `social:feed` (GET).

**Pré-condições e dados:** dois autores, publicações com termos no título e no conteúdo, datas diferentes com um empate, publicações arquivadas e uma com comentários e curtidas. Para comentários, usar dois posts, um encadeamento com três níveis e quantidade para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o feed, aplicar o termo ou limpar os filtros conforme a variação e conferir a lista devolvida. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Termo que combina com título ou conteúdo; post arquivado de outra conta | Retornar correspondências das publicações visíveis. |
| V02 | Termo sem resultado | Exibir a mensagem de lista vazia. |
| V03 | Limpeza da busca por URL | Oferecer a opção de limpar e recuperar o feed sem filtro. |
| V04 | Acionar Limpar filtros no navegador | Limpar o formulário e recuperar o feed padrão. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para execução.

### SPEC-S3-US31104-filtros-ordem — Combinar filtros, ordenação e paginação no feed

**Objetivo:** Combinar filtros, ordenação e paginação no feed.

**Origem:** US #31104 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `social:feed` (GET).

**Pré-condições e dados:** dois autores, publicações com termos no título e no conteúdo, datas diferentes com um empate, publicações arquivadas e uma com comentários e curtidas. Para comentários, usar dois posts, um encadeamento com três níveis e quantidade para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Aplicar datas e ordenação da variação, consultar os resultados ou erros e navegar entre páginas quando houver. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Intervalo válido e datas ou ordenação inválidas | Incluir os limites válidos e exibir erro nas entradas inválidas. |
| V02 | Ordenação cronológica e por relevância | Aplicar a ordem, priorizando correspondência de título em relevância. |
| V03 | Busca e filtros com página seguinte | Preservar consulta e ordenação ao paginar. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
