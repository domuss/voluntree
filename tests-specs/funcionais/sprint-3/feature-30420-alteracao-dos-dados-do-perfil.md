# Sprint 3 — Feature #30420: Alteração dos dados do perfil

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#clara-almeida)

**Classificação:** especificação funcional de aceitação. **Responsável:** Clara Almeida. **Fonte:** export do OpenProject de 30/11/2026, pp. 1–8.

A edição pelo admin complementa a [especificação da Sprint 1](../sprint-1/feature-30420-alteracao-dos-dados-do-perfil.md). A melhoria #34307 abrange a edição pela aplicação.

## US #31100 — Alteração dos dados do perfil pelo admin

**Estado no OpenProject:** CAs #32185–#32187 em `Closed`; US da Sprint 1.

### TC-S3-US31100-CA32185 — Salvar alterações de perfil no admin

**Objetivo:** Salvar alterações de perfil no admin.

**Origem:** CA #32185. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `admin:user_user_change`; métodos `GET/POST`.

**Pré-condições e dados:** Conta administrativa autenticada, usuário ativo existente e e-mail já usado por outra conta.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Entrar no admin, editar nome, e-mail e foto de um usuário e reabrir. | Os campos editáveis são salvos e exibidos com os novos valores. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US31100-CA32186 — Recusar e-mail já usado no admin

**Objetivo:** Recusar e-mail já usado no admin.

**Origem:** CA #32186. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `admin:user_user_change`; métodos `GET/POST`.

**Pré-condições e dados:** Conta administrativa autenticada, usuário ativo existente e e-mail já usado por outra conta.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Validar ou enviar o formulário administrativo de edição com o e-mail ocupado e conferir o tratamento do campo. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Validar e-mail já usado por outra conta, inclusive sem distinção de caixa | Rejeitar a duplicidade no formulário. |
| V02 | Enviar e-mail duplicado pela tela de edição | Exibir erro e manter o valor original gravado. |

**Automação:** Teste de componente, Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US31100-CA32187 — Preservar o tipo de usuário após a criação

**Objetivo:** Preservar o tipo de usuário após a criação.

**Origem:** CA #32187. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `admin:user_user_change`; métodos `GET/POST`.

**Pré-condições e dados:** Conta administrativa autenticada, usuário ativo existente e e-mail já usado por outra conta.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Conferir o tipo exibido no admin e tentar enviar outro valor no POST de edição. | O tipo é somente leitura e o vínculo existente permanece após a edição. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

## Melhoria #34307 — Edição do perfil pela aplicação

**Estado no OpenProject:** `Confirmed`; tarefas e CAs em `New`. **Tarefas:** #34627–#34629.

### TC-S3-MEL34307-CA34652 — Editar o próprio perfil pela aplicação

**Objetivo:** Editar o próprio perfil pela aplicação.

**Origem:** CA #34652. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** Alvo de edição do próprio perfil; rota pendente na baseline.

**Pré-condições e dados:** Duas contas autenticáveis com e-mails diferentes. Preparar uma sessão para a conta titular e outra para a tentativa de edição alheia.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Pela aplicação, editar nome e e-mail próprios com dados válidos e reabrir o perfil. | Alterações persistem e a interface confirma o salvamento. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-MEL34307-CA34653 — Validar nome e e-mail no perfil

**Objetivo:** Validar nome e e-mail no perfil.

**Origem:** CA #34653. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** Alvo de edição do próprio perfil; rota pendente na baseline.

**Pré-condições e dados:** Duas contas autenticáveis com e-mails diferentes. Preparar uma sessão para a conta titular e outra para a tentativa de edição alheia.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar o formulário de edição do próprio perfil com apenas a entrada inválida da variação e reconsultar a conta. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Nome vazio | Informar erro no nome e preservar os dados anteriores. |
| V02 | E-mail inválido | Informar erro no e-mail e preservar os dados anteriores. |
| V03 | E-mail de outra conta | Informar duplicidade e preservar o e-mail anterior. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-MEL34307-CA34654 — Restringir edição e proteger privilégios

**Objetivo:** Restringir edição e proteger privilégios.

**Origem:** CA #34654. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** Alvo de edição do próprio perfil; rota pendente na baseline.

**Pré-condições e dados:** Duas contas autenticáveis com e-mails diferentes. Preparar uma sessão para a conta titular e outra para a tentativa de edição alheia.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Tentar editar os dados com a sessão ou os campos adulterados da variação e conferir o registro original. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Outra sessão tenta editar os dados | Recusar e preservar os dados da conta titular. |
| V02 | Titular envia campos protegidos | Preservar tipo e privilégios. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.
