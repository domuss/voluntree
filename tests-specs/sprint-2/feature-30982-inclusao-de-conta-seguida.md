# Sprint 2 — Feature #30982: Inclusão de conta seguida

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

**Tarefas da feature:** #32610 — Criar testes da funcionalidade (Sprint 2).

## US #31116 — Inclusão de conta seguida

**Fonte:** Version `Sprint 2`; status `New`; prioridade `Normal`.

**Descrição da US:** **DADO** que o usuário esteja autenticado e esteja visualizando uma conta que ainda não segue **QUANDO** selecionar a opção **Seguir** **ENTÃO** o sistema deverá registrar a relação entre as contas e indicar que a conta passou a ser seguida.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32605 | [back] Implementar relação de contas seguidas | Sprint 2 |
| #32606 | [back] Implementar regra para impedir seguir a própria conta | Sprint 2 |
| #32607 | [back] Implementar regra para impedir duplicidade | Sprint 2 |
| #32608 | [front] Implementar ação/botão Seguir | Sprint 2 |
| #32609 | Integrar front-end e back-end | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32611 — CA01 — Um usuário autenticado deve poder seguir outra conta | — | Sprint 2 | Especificado abaixo |
| #32612 — CA02 — Uma conta não deve poder seguir a si própria | — | Sprint 2 | Especificado abaixo |
| #32613 — CA03 — Não deve ser permitido criar mais de uma relação de seguimento entre as mesmas contas. | — | Sprint 2 | Especificado abaixo |
| #32614 — CA04 — Após seguir uma conta, a relação deve permanecer registrada no sistema. | — | Sprint 2 | Especificado abaixo |
| #32615 — CA05 — Após a operação ser concluída, a interface deve indicar que aquela conta está sendo seguida. | — | Sprint 2 | Especificado abaixo |


### TC-S2-US31116-CA32611 — Seguir outra conta autenticado

**Objetivo:** Seguir outra conta autenticado.

**Origem:** CA #32611. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; conta Casa Amiga existente e ainda não seguida. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Casa Amiga e acionar Seguir. | A operação é concluída. |
| 2 | Consultar a relação entre as contas. | Clara passa a seguir Casa Amiga. |

### TC-S2-US31116-CA32612 — Impedir seguir a própria conta

**Objetivo:** Impedir seguir a própria conta.

**Origem:** CA #32612. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada sem relação consigo mesma. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Tentar seguir a própria conta, inclusive por requisição direta. | A operação não é permitida. |
| 2 | Consultar as relações de Clara. | Nenhuma relação de seguimento consigo mesma foi criada. |

### TC-S2-US31116-CA32613 — Impedir seguimento duplicado

**Objetivo:** Impedir seguimento duplicado.

**Origem:** CA #32613. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e já seguindo Casa Amiga. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Reenviar a solicitação de seguir Casa Amiga. | Não é criada uma segunda relação. |
| 2 | Consultar a quantidade de relações entre as duas contas. | Existe exatamente uma relação de Clara para Casa Amiga. |

### TC-S2-US31116-CA32614 — Persistir relação de seguimento

**Objetivo:** Persistir relação de seguimento.

**Origem:** CA #32614. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; Casa Amiga ainda não seguida. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Seguir Casa Amiga e encerrar a sessão. | A relação é registrada e a sessão é encerrada. |
| 2 | Entrar novamente e consultar Casa Amiga. | A relação de seguimento permanece registrada. |

### TC-S2-US31116-CA32615 — Atualizar interface após seguir

**Objetivo:** Atualizar interface após seguir.

**Origem:** CA #32615. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; Casa Amiga ainda não seguida. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Seguir em Casa Amiga. | A operação é concluída. |
| 2 | Conferir o botão/indicador e recarregar a página. | A interface indica que a conta está sendo seguida, inclusive após recarregar. |
