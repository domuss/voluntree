# Sprint 2 — Feature #32630: Curtida em Post

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #32634 — Inclusão e Remoção de Curtida em Post

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** DADO que o usuário esteja autenticado no sistema e visualizando um post QUANDO acionar a ação de curtir ou descurtir ENTÃO o sistema deve registrar ou remover a curtida do usuário e atualizar o contador do post.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32635 | [back] Implementar modelo e endpoint para curtir/descurtir post | Sprint 2 |
| #32636 | [back] Implementar regra para impedir duplicidade de curtida no mesmo post | Sprint 2 |
| #32637 | [front] Criar ação/botão de curtida e contador no card do post | Sprint 2 |
| #32642 | Criar testes da funcionalidade | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32643 — CA01 - Um usuário autenticado deve poder curtir um post | — | Sprint 2 | Especificado abaixo |
| #32644 — CA02 - Caso o usuário já tenha curtido o post, acionar a ação novamente deve remover a curtida | — | Sprint 2 | Especificado abaixo |
| #32645 — CA03 - Não deve ser permitido criar mais de uma relação de curtida do mesmo usuário no mesmo post | — | Sprint 2 | Especificado abaixo |
| #32646 — CA04 - Após a operação ser concluída, a interface deve indicar o estado atual do botão e o total atualizado de curtidas | — | Sprint 2 | Especificado abaixo |


### TC-S2-US32634-CA32643 — Curtir post como usuário autenticado

**Objetivo:** Curtir post como usuário autenticado.

**Origem:** CA #32643. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32630. **US:** #32634.

**Contrato HTTP:** `social:like_post / social:feed / social:post_detail`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada; post da ONG Casa Amiga com 0 curtidas e sem curtida de Clara. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Curtir (POST action=like). | A curtida é registrada; JSON liked=true e count=1; o navegador atualiza o cartão sem recarregar. |
| 2 | Consultar a relação e o post. | Existe uma curtida de Clara para o post. |

**Regra/limite:** O botão alterna Curtir/Descurtir, mas o HTTP envia action=like ou action=unlike, ambas idempotentes. Accept: application/json retorna 200 com liked/count; formulário comum retorna 302 ao detalhe. O ator vem da sessão; PostLike(post, user) tem unique_post_like. Não substituir pelo antigo endpoint proposto de toggle sem payload.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#curtidas).

### TC-S2-US32634-CA32644 — Remover curtida ao acionar novamente

**Objetivo:** Remover curtida ao acionar novamente.

**Origem:** CA #32644. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32630. **US:** #32634.

**Contrato HTTP:** `social:like_post / social:feed / social:post_detail`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada e já tendo curtido um post. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Descurtir (POST action=unlike). | Somente a curtida de Clara é removida; o botão volta a Curtir e o total diminui uma unidade. |
| 2 | Consultar a relação de curtida de Clara. | Não existe mais relação de Clara com esse post. |

**Regra/limite:** O botão alterna Curtir/Descurtir, mas o HTTP envia action=like ou action=unlike, ambas idempotentes. Accept: application/json retorna 200 com liked/count; formulário comum retorna 302 ao detalhe. O ator vem da sessão; PostLike(post, user) tem unique_post_like. Não substituir pelo antigo endpoint proposto de toggle sem payload.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#curtidas).

### TC-S2-US32634-CA32645 — Manter no máximo uma curtida por usuário e post

**Objetivo:** Manter no máximo uma curtida por usuário e post.

**Origem:** CA #32645. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32630. **US:** #32634.

**Contrato HTTP:** `social:like_post / social:feed / social:post_detail`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada; post ativo de CASA, inicialmente sem curtida de Clara. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | No HTTP, enviar action=like duas vezes e depois action=unlike duas vezes; no navegador, alternar ações e tentar novo clique enquanto a primeira resposta está pendente. | A sequência HTTP produz estados 1,1,0,0. O botão fica desabilitado durante requisição pendente e volta ao estado confirmado após a resposta. |
| 2 | Reconsultar os vínculos após cada operação e recarregar o cartão. | Há no máximo um PostLike por usuário/post; o indicador e contador coincidem com o banco. |

**Regra/limite:** O botão alterna Curtir/Descurtir, mas o HTTP envia action=like ou action=unlike, ambas idempotentes. Accept: application/json retorna 200 com liked/count; formulário comum retorna 302 ao detalhe. O ator vem da sessão; PostLike(post, user) tem unique_post_like. Não substituir pelo antigo endpoint proposto de toggle sem payload.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#curtidas).

### SPEC-S2-US32634-CA32646 — Atualizar botão e total de curtidas

**Objetivo:** Atualizar botão e total de curtidas.

**Origem:** CA #32646. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32630. **US:** #32634.

**Contrato HTTP:** `social:like_post / social:feed / social:post_detail`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada; post com 2 curtidas de outros usuários; recriar o estado inicial para cada variação. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar a ação da variação no post. | A operação é concluída. |
| 2 | Conferir botão, contador e estado após recarregar. | O botão e o total coincidem com a variação e permanecem coerentes após recarregar. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Clara ainda não curtiu; curtir | Botão ativo; total 3 |
| V02 | Clara já curtiu (total inicial 3); descurtir | Botão inativo; total 2 |

**Regra/limite:** O botão alterna Curtir/Descurtir, mas o HTTP envia action=like ou action=unlike, ambas idempotentes. Accept: application/json retorna 200 com liked/count; formulário comum retorna 302 ao detalhe. O ator vem da sessão; PostLike(post, user) tem unique_post_like. Não substituir pelo antigo endpoint proposto de toggle sem payload.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#curtidas).

### SPEC-S2-US32634-acesso-curtida — Proteger a operação de curtir post

**Objetivo:** Proteger a operação de curtir post.

**Origem:** US #32634 e contrato de autorização derivado das fontes. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32630. **US:** #32634.

**Contrato HTTP:** `social:like_post / social:feed / social:post_detail`; métodos `GET/POST`.

**Pré-condições e dados:** Post de Casa Amiga existente; Clara nas variações autenticadas; inicialmente sem curtidas de Clara. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a requisição da variação à ação de curtida. | A resposta corresponde à recusa prevista. |
| 2 | Reconsultar total e estado de Clara. | A tentativa recusada não modifica total nem relação de curtida. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Anônimo; POST em post válido; action=like válido | 302 para login; total inalterado |
| V02 | Clara autenticada; GET na mutação | 405; total inalterado |
| V03 | Clara autenticada; POST em post inexistente; action=like válido | 404; sem relação |
| V04 | Clara autenticada; POST em post válido; CSRF ausente e depois inválido; action=like válido | 403 em cada tentativa; total e relação inalterados |
| V05 | Clara autenticada; post ativo; action ausente ou diferente de like/unlike | 400; total e vínculos inalterados |
| V06 | Clara autenticada; post arquivado; action=like válido | 404; total e vínculos inalterados |

**Regra/limite:** O botão alterna Curtir/Descurtir, mas o HTTP envia action=like ou action=unlike, ambas idempotentes. Accept: application/json retorna 200 com liked/count; formulário comum retorna 302 ao detalhe. O ator vem da sessão; PostLike(post, user) tem unique_post_like. Não substituir pelo antigo endpoint proposto de toggle sem payload. V04 usa enforce_csrf_checks=True e controle positivo com token real. Para verificar 404 usar action válida; ação ausente falha antes da busca do post.

**Automação:** Funcional HTTP. [Contrato](../README.md#curtidas).
