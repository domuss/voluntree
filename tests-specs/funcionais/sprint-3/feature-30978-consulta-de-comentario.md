# Sprint 3 — Feature #30978: Consulta de Comentário

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#mariana-sarinho)

**Classificação:** especificação funcional de aceitação. **Responsável:** Mariana Sarinho. **Fonte:** export do OpenProject de 30/11/2026, pp. 2 e 11–12.

## US #31111 — Listagem de Comentários com Aninhamento

**Estado no OpenProject:** `New`; tarefas em `Closed`. **Tarefas:** #35076, #35077.

### SPEC-S3-US31111-aninhamento — Apresentar comentários aninhados e isolar o post

**Objetivo:** Apresentar comentários aninhados e isolar o post.

**Origem:** US #31111 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `social:post_detail` e `social:add_comment` (GET para consulta de comentários).

**Pré-condições e dados:** dois autores, publicações com termos no título e no conteúdo, datas diferentes com um empate, publicações arquivadas e uma com comentários e curtidas. Para comentários, usar dois posts, um encadeamento com três níveis e quantidade para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar a página de comentários da variação e comparar IDs, hierarquia, contexto dos pais e total. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Pai, resposta e descendente com comentários de outro post | Preservar hierarquia, ordem, contagem e isolamento. |
| V02 | Segunda página com pai fora da página ou removido | Preservar o pai como contexto e contar apenas ativos. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US31111-vazio — Informar que o post está sem comentários

**Objetivo:** Informar que o post está sem comentários.

**Origem:** US #31111 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `social:post_detail` e `social:add_comment` (GET para consulta de comentários).

**Pré-condições e dados:** dois autores, publicações com termos no título e no conteúdo, datas diferentes com um empate, publicações arquivadas e uma com comentários e curtidas. Para comentários, usar dois posts, um encadeamento com três níveis e quantidade para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir uma publicação sem comentários e inspecionar a área da lista. | A interface informa que ainda não há comentários e mostra total zero. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
