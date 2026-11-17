# Sprint 2 — Feature #30978: Consulta de Comentário

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31110 — Listagem básica de Comentários

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D27.

### TC-S2-US31110-listagem — Exibir comentários do post com conteúdo seguro e contagem correta

**Objetivo:** Exibir comentários do post com conteúdo seguro e contagem correta.

**Origem:** US #31110 + D27; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30978. **US:** #31110.

**Contrato HTTP:** `social:post_detail / social:add_comment`; métodos `GET`.

**Pré-condições e dados:** CLARA autenticada; post de CASA com comentários ativos A/B em instantes distintos; comentário de outro post e comentário excluído; duas curtidas. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir comentários do post selecionado no detalhe. | Autor, texto e data de A/B aparecem em ordem cronológica; comentário alheio e texto excluído não aparecem. |
| 2 | Usar conteúdo <script>alert(1)</script> em um comentário e conferir total. | Texto é escapado sem execução; contador considera somente comentários ativos, sem multiplicação por curtidas ou contexto. |
| 3 | Ocultar e mostrar comentários. | A seção alterna sem alterar comentários ou contador. |

**Regra/limite:** D27: contrato aprovado nesta conversa. JSON GET comments retorna count/page/num_pages/results/html; results só contém os comentários ativos da página, não ancestrais de contexto.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#comentarios_listagem).

### SPEC-S2-US31110-paginacao-contexto — Paginar comentários mantendo contexto das respostas

**Objetivo:** Paginar comentários mantendo contexto das respostas.

**Origem:** US #31110 + D27; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30978. **US:** #31110.

**Contrato HTTP:** `social:add_comment / social:post_detail`; métodos `GET`.

**Pré-condições e dados:** SOCIAL-COMMENTS: 22 comentários ativos com datas distintas; último responde ao primeiro; um excluído separado. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a página da variação. | O conjunto de resultados ativos corresponde à página, em ordem cronológica. |
| 2 | Conferir contexto, contador e navegação. | Total é 22; ancestrais fora da página são apenas contexto, sem duplicar o contador nem results. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | page=1 | 20 comentários ativos mais antigos |
| V02 | page=2 | 2 ativos mais recentes; ancestral do último aparece como contexto |
| V03 | Excluir o primeiro comentário e consultar page=2 mantendo sua resposta ativa | Texto do pai removido; marcador/contexto preserva a conversa; total ativo 21 |

**Regra/limite:** D27: contrato aprovado nesta conversa. No navegador, navegação usa JS real, loading/aria-busy e resposta HTML parcial. Recriar a massa antes de cada variação.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#comentarios_listagem).

### SPEC-S2-US31110-acesso-vazio — Consultar vazio e recusar post indisponível

**Objetivo:** Consultar vazio e recusar post indisponível.

**Origem:** US #31110 + D27; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30978. **US:** #31110.

**Contrato HTTP:** `social:add_comment / social:post_detail`; métodos `GET`.

**Pré-condições e dados:** Post ativo sem comentários; post arquivado de CASA e outro PK inexistente. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar comentários no estado da variação. | Resposta e apresentação correspondem à variação. |
| 2 | Conferir banco e conteúdo retornado. | Consulta não altera contador nem revela comentário de post indisponível. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Autenticado; post ativo sem comentários | 200; count=0 e estado vazio |
| V02 | Anônimo; post ativo | 302 para login |
| V03 | Autenticado; post inexistente | 404 |
| V04 | CLARA; post arquivado de CASA | 404 |

**Regra/limite:** D27: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#comentarios_listagem).
