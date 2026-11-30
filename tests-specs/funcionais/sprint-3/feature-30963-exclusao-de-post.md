# Sprint 3 — Feature #30963: Exclusão de Post

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#mariana-sarinho)

**Classificação:** especificação funcional de aceitação. **Responsável:** Mariana Sarinho. **Fonte:** export do OpenProject de 30/11/2026, pp. 2 e 11–12.

## US #31109 — Exclusão de Post com Soft Delete e Reset

**Estado no OpenProject:** `New`; tarefas em `Closed`. **Tarefas:** #35073, #35075.

### SPEC-S3-US31109-arquivar-restaurar — Arquivar e restaurar o próprio post preservando os vínculos

**Objetivo:** Arquivar e restaurar o próprio post preservando os vínculos.

**Origem:** US #31109 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `social:feed` e `social:post_detail` (GET); `social:delete_post` e `social:archive_post` (POST).

**Pré-condições e dados:** dois autores, publicações com termos no título e no conteúdo, datas diferentes com um empate, publicações arquivadas e uma com comentários e curtidas. Para comentários, usar dois posts, um encadeamento com três níveis e quantidade para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Com a sessão da variação, consultar, arquivar ou restaurar o post. Conferir o estado, a visibilidade e os vínculos após a operação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Autor arquiva, repete a requisição e restaura | Preservar o horário da primeira operação, conteúdo, comentários e curtidas e restaurar o estado ativo. |
| V02 | Outra conta consulta ou tenta alterar o post arquivado | Ocultar o post e recusar alteração ou restauração alheia. |
| V03 | Atualizar o feed ao arquivar e restaurar pela interface | Retirar o post do feed público e voltar a apresentá-lo após restaurar. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para execução.
