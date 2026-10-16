# Sprint 2 — Feature #32630: Curtida em Post

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32634 — Inclusão e Remoção de Curtida em Post

**Fonte:** Version `Sprint 2`; status `New`; prioridade `Normal`.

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

**Origem:** CA #32643. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; post da ONG Casa Amiga com 0 curtidas e sem curtida de Clara. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Curtir no post. | A curtida é registrada. |
| 2 | Consultar a relação e o post. | Existe uma curtida de Clara para o post. |

### TC-S2-US32634-CA32644 — Remover curtida ao acionar novamente

**Objetivo:** Remover curtida ao acionar novamente.

**Origem:** CA #32644. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e já tendo curtido um post. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar novamente o botão de curtida no post. | A curtida é removida. |
| 2 | Consultar a relação de curtida de Clara. | Não existe mais relação de Clara com esse post. |

### TC-S2-US32634-CA32645 — Manter no máximo uma curtida por usuário e post

**Objetivo:** Manter no máximo uma curtida por usuário e post.

**Origem:** CA #32645. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; post disponível. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar repetidamente a ação de curtida no mesmo post. | Cada ação alterna o estado sem acumular relações duplicadas. |
| 2 | Após cada ação, consultar as relações entre Clara e o post. | A quantidade permanece em 0 ou 1; nunca é maior que 1. |

### SPEC-S2-US32634-CA32646 — Atualizar botão e total de curtidas

**Objetivo:** Atualizar botão e total de curtidas.

**Origem:** CA #32646. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; post com 2 curtidas de outros usuários; recriar o estado inicial para cada variação. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar a ação da variação no post. | A operação é concluída. |
| 2 | Conferir botão, contador e estado após recarregar. | O botão e o total coincidem com a variação e permanecem coerentes após recarregar. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Clara ainda não curtiu; curtir | Botão ativo; total 3 |
| V02 | Clara já curtiu (total inicial 3); descurtir | Botão inativo; total 2 |
