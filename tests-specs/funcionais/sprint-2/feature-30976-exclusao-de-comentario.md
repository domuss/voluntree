# Sprint 2 — Feature #30976: Exclusão de Comentário

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31112 — Exclusão de Comentário

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D29.

### SPEC-S2-US31112-exclusao — Excluir comentário preservando respostas e contando uma vez

**Objetivo:** Excluir comentário preservando respostas e contando uma vez.

**Origem:** US #31112 + D29; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30976. **US:** #31112.

**Contrato HTTP:** `social:delete_comment / social:post_detail`; métodos `POST/DELETE/GET`.

**Pré-condições e dados:** Post de CASA; comentário pai de CLARA e resposta de JOAO; total ativo 2; atores da variação autenticados. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar exclusão do pai e confirmar como ator permitido. | Texto do pai fica vazio e deleted_at preenchido; resposta permanece; total ativo cai de 2 para 1. |
| 2 | Reconsultar conversa e repetir a exclusão no HTTP. | Marcador de excluído preserva contexto; resposta continua visível; repetição mantém total 1, sem segundo decremento. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | CLARA, autora do comentário | Exclusão permitida |
| V02 | CASA, autora do post | Exclusão permitida |

**Regra/limite:** D29: contrato aprovado nesta conversa. DELETE/JSON retorna 200 id/count; POST HTML retorna 302 ao detalhe. No navegador usar diálogo social-confirm-dialog e aguardar atualização da seção.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#comentarios_exclusao).

### TC-S2-US31112-cancelar — Cancelar confirmação de exclusão de comentário

**Objetivo:** Cancelar confirmação de exclusão de comentário.

**Origem:** US #31112 + D29; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30976. **US:** #31112.

**Contrato HTTP:** `social:delete_comment / social:post_detail`; métodos `GET`.

**Pré-condições e dados:** Autor do comentário autenticado; comentário ativo com texto e total conhecidos. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar exclusão e cancelar o diálogo. | Diálogo fecha sem enviar mutação. |
| 2 | Recarregar a conversa. | Comentário continua ativo com texto original e contador inalterado. |

**Regra/limite:** D29: contrato aprovado nesta conversa.

**Automação:** Funcional navegador. [Contrato](../README.md#comentarios_exclusao).

### SPEC-S2-US31112-protecao — Recusar exclusão de comentário não autorizada

**Objetivo:** Recusar exclusão de comentário não autorizada.

**Origem:** US #31112 + D29; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30976. **US:** #31112.

**Contrato HTTP:** `social:delete_comment`; métodos `GET/POST/DELETE`.

**Pré-condições e dados:** Post de CASA; comentário de CLARA; JOAO terceiro; comentário arquivado e PK inexistente conforme variação. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Tentar exclusão na condição da variação. | Recusa conforme esperado; terceiro também não recebe botão na interface. |
| 2 | Reconsultar comentário, respostas e total. | Texto, deleted_at, respostas e contador permanecem originais. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | JOAO; DELETE comentário de Clara no post de Casa | 403 |
| V02 | Autor; GET na mutação | 405 |
| V03 | Anônimo; POST ou DELETE, separadamente | 302 para login |
| V04 | Autor; comentário em post arquivado | 404 |
| V05 | Autor; comentário inexistente | 404 |
| V06 | Autor; DELETE sem CSRF válido | 403 |

**Regra/limite:** D29: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP. [Contrato](../README.md#comentarios_exclusao).
