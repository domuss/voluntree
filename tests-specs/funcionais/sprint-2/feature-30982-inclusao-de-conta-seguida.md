# Sprint 2 — Feature #30982: Inclusão de conta seguida

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31116 — Inclusão de conta seguida

**Fonte:** Version `Sprint 2`; status `New`.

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

**Origem:** CA #32611. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30982. **US:** #31116.

**Contrato HTTP:** `user:follow / user:profile`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada; conta Casa Amiga existente e ainda não seguida. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a página da conta Casa Amiga e acionar Seguir. | POST user:follow retorna à página da conta; Follow(Clara, Casa) é criado uma vez. |
| 2 | Consultar a relação entre as contas. | Clara passa a seguir Casa Amiga. |

**Regra/limite:** D20: o CA exige impedir auto-seguimento e preservar vínculos; não fixa status HTTP. Binding atual retorna 302 para user:profile com mensagem. Follow(follower, followed) possui constraints unique_account_follow e prevent_self_follow.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#seguir).

### TC-S2-US31116-CA32612 — Impedir seguir a própria conta

**Objetivo:** Impedir seguir a própria conta.

**Origem:** CA #32612. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30982. **US:** #31116.

**Contrato HTTP:** `user:follow / user:profile`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada sem relação consigo mesma. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a própria página e tentar seguir a si por POST direto. | A interface não oferece Seguir para si; POST retorna à própria página com mensagem de impedimento, sem vínculo. |
| 2 | Consultar as relações de Clara. | Nenhuma relação de seguimento consigo mesma foi criada. |

**Regra/limite:** D20: o CA exige impedir auto-seguimento e preservar vínculos; não fixa status HTTP. Binding atual retorna 302 para user:profile com mensagem. Follow(follower, followed) possui constraints unique_account_follow e prevent_self_follow.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#seguir).

### TC-S2-US31116-CA32613 — Impedir seguimento duplicado

**Objetivo:** Impedir seguimento duplicado.

**Origem:** CA #32613. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30982. **US:** #31116.

**Contrato HTTP:** `user:follow / user:profile`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada e já seguindo Casa Amiga. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Reenviar a solicitação de seguir Casa Amiga. | Não é criada uma segunda relação. |
| 2 | Consultar a quantidade de relações entre as duas contas. | Existe exatamente uma relação de Clara para Casa Amiga. |

**Regra/limite:** D20: o CA exige impedir auto-seguimento e preservar vínculos; não fixa status HTTP. Binding atual retorna 302 para user:profile com mensagem. Follow(follower, followed) possui constraints unique_account_follow e prevent_self_follow.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#seguir).

### TC-S2-US31116-CA32614 — Persistir relação de seguimento

**Objetivo:** Persistir relação de seguimento.

**Origem:** CA #32614. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30982. **US:** #31116.

**Contrato HTTP:** `user:follow / user:profile`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada; Casa Amiga ainda não seguida. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Seguir Casa Amiga e encerrar a sessão. | A relação é registrada e a sessão é encerrada. |
| 2 | Entrar novamente e consultar Casa Amiga. | A relação de seguimento permanece registrada. |

**Regra/limite:** D20: o CA exige impedir auto-seguimento e preservar vínculos; não fixa status HTTP. Binding atual retorna 302 para user:profile com mensagem. Follow(follower, followed) possui constraints unique_account_follow e prevent_self_follow.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#seguir).

### TC-S2-US31116-CA32615 — Atualizar interface após seguir

**Objetivo:** Atualizar interface após seguir.

**Origem:** CA #32615. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30982. **US:** #31116.

**Contrato HTTP:** `user:follow / user:profile`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada; Casa Amiga ainda não seguida. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Seguir em Casa Amiga. | A operação é concluída. |
| 2 | Conferir o botão/indicador e recarregar a página. | A interface indica que a conta está sendo seguida, inclusive após recarregar. |

**Regra/limite:** D20: o CA exige impedir auto-seguimento e preservar vínculos; não fixa status HTTP. Binding atual retorna 302 para user:profile com mensagem. Follow(follower, followed) possui constraints unique_account_follow e prevent_self_follow.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#seguir).

### SPEC-S2-US31116-acesso-seguimento — Proteger a operação de seguir conta

**Objetivo:** Proteger a operação de seguir conta.

**Origem:** US #31116 e contrato de autorização derivado das fontes. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30982. **US:** #31116.

**Contrato HTTP:** `user:follow / user:profile`; métodos `GET/POST`.

**Pré-condições e dados:** Casa Amiga existente; sessão de Clara nas variações autenticadas; nenhuma relação inicial. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a requisição da variação à operação de seguir. | A resposta corresponde à recusa prevista. |
| 2 | Conferir as relações após uma nova consulta. | Nenhum seguimento é criado pela tentativa recusada; o ator nunca é recebido livremente do formulário. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Anônimo; POST com alvo válido | 302 para login; sem relação |
| V02 | Clara autenticada; GET na mutação | 405; sem relação |
| V03 | Clara autenticada; POST com alvo inexistente | 404; sem relação |
| V04 | Clara autenticada; POST com alvo válido; CSRF ausente e depois inválido | 403 em cada tentativa; sem relação |
| V05 | Clara autenticada; POST para conta Casa Amiga inativa | 404; sem relação |

**Regra/limite:** D20: o CA exige impedir auto-seguimento e preservar vínculos; não fixa status HTTP. Binding atual retorna 302 para user:profile com mensagem. Follow(follower, followed) possui constraints unique_account_follow e prevent_self_follow. V04 usa enforce_csrf_checks=True com dados válidos, testa token ausente e inválido e depois controle positivo com token real.

**Automação:** Funcional HTTP. [Contrato](../README.md#seguir).
