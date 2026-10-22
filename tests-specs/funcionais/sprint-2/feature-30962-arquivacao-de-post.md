# Sprint 2 — Feature #30962: Arquivação de Post

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31107 — Arquivação de Post

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D26.

### TC-S2-US31107-arquivar-restaurar — Arquivar e restaurar preservando relações

**Objetivo:** Arquivar e restaurar preservando relações.

**Origem:** US #31107 + D26; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30962. **US:** #31107.

**Contrato HTTP:** `social:archive_post / social:archived_posts / social:my_posts / social:feed`; métodos `GET/POST`.

**Pré-condições e dados:** CASA autora de post ativo; comentário e curtida de Clara; contextos independentes CASA/CLARA; guardar conteúdo, PKs e criação. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Como autora, solicitar arquivamento e primeiro cancelar a confirmação. | Não há mutação; post continua ativo e visível. |
| 2 | Solicitar novamente e confirmar action=archive. | archived_at é preenchido; post sai do feed, das listas ativas próprias e por autor; autora o encontra em Arquivadas. |
| 3 | Como Clara, consultar feed, lista por autor e URL direta do post. | Post não é listado e URL direta retorna 404; Clara não pode restaurá-lo. |
| 4 | Como autora, solicitar restauração e cancelar; depois confirmar action=restore. | Cancelar mantém arquivado; confirmar zera archived_at e o post volta às listas ativas, com comentários/curtidas, texto, autor e created_at originais. |

**Regra/limite:** D26: contrato aprovado nesta conversa. Arquivamento/restauração usam diálogo HTML social-confirm-dialog no JS e confirmação nativa como alternativa. HTTP: 200 JSON id/archived/message ou 302 para Arquivadas/Minhas publicações. O ator deve ser sempre a sessão.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#post_arquivo).

### SPEC-S2-US31107-protecao — Recusar arquivamento sem autorização ou ação válida

**Objetivo:** Recusar arquivamento sem autorização ou ação válida.

**Origem:** US #31107 + D26; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30962. **US:** #31107.

**Contrato HTTP:** `social:archive_post`; métodos `GET/POST`.

**Pré-condições e dados:** Post de CASA com relações preserváveis; demais dados válidos. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a ação da variação. | Recusa conforme o resultado esperado. |
| 2 | Conferir post, relações e listas. | Conteúdo, archived_at e relações originais não mudam. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | CLARA; action=archive e depois restore, separadamente | 403 nas duas tentativas |
| V02 | CASA; GET na mutação | 405 |
| V03 | CASA; action ausente/inválida | 400 |
| V04 | Anônimo; POST válido | 302 para login |
| V05 | CASA; POST sem CSRF válido | 403 |

**Regra/limite:** D26: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP. [Contrato](../README.md#post_arquivo).

### SPEC-S2-US31107-interacoes — Bloquear alterações em post arquivado

**Objetivo:** Bloquear alterações em post arquivado.

**Origem:** US #31107 + D26; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30962. **US:** #31107.

**Contrato HTTP:** `social:edit_post / social:like_post / social:add_comment / social:delete_comment`; métodos `POST/PATCH/DELETE`.

**Pré-condições e dados:** Post arquivado de CASA com comentário e curtida existentes; CASA autenticada para eliminar falta de autoria como motivo da recusa. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Tentar a mutação da variação no post arquivado. | 404; estado não alterado. |
| 2 | Conferir texto, comentários e curtidas. | Todas as relações e contagens originais permanecem; UI de arquivado não oferece as mutações bloqueadas. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | PATCH edição válida | 404 |
| V02 | POST action=like e depois unlike, separadamente | 404 em cada tentativa |
| V03 | POST comentário válido | 404 |
| V04 | DELETE comentário existente | 404 |

**Regra/limite:** D26: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP. [Contrato](../README.md#post_arquivo).
