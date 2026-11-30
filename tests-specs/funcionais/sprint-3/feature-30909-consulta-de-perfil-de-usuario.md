# Sprint 3 — Feature #30909: Consulta de perfil de usuário

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#clara-almeida)

**Classificação:** especificação funcional de aceitação. **Responsável:** Clara Almeida. **Fonte:** export do OpenProject de 30/11/2026, pp. 1–8.

## US #31096 — Consulta de perfil de outro usuário com seguindo e seguidores

**Estado no OpenProject:** `New`. **Tarefas:** #34603–#34605.

### TC-S3-US31096-CA34637 — Consultar vínculos da conta visitada

**Objetivo:** Consultar vínculos da conta visitada.

**Origem:** CA #34637. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `user:profile` (GET) e menu da sessão. Os atalhos sociais ainda estão pendentes na baseline.

**Pré-condições e dados:** Contas A e B ativas com vínculos em direções distintas, conta C sem vínculos, conta D inativa e ID inexistente. Manter e-mails diferentes e dados pessoais de B para detectar vazamento.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Entrar como A e abrir o perfil de B. | Os totais e vínculos apresentados pertencem a B. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-US31096-CA34639 — Tratar perfil sem vínculos e conta indisponível

**Objetivo:** Tratar perfil sem vínculos e conta indisponível.

**Origem:** CA #34639. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `user:profile` (GET) e menu da sessão. Os atalhos sociais ainda estão pendentes na baseline.

**Pré-condições e dados:** Contas A e B ativas com vínculos em direções distintas, conta C sem vínculos, conta D inativa e ID inexistente. Manter e-mails diferentes e dados pessoais de B para detectar vazamento.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o perfil com vínculo, estado ou ID da variação e conferir o resultado da consulta. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Conta ativa sem vínculos, própria ou visitada | Mostrar o estado sem vínculos ou totais zero. |
| V02 | Conta inativa ou ID inexistente | Recusar a consulta sem revelar dados. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-US31096-CA34641 — Proteger dados da conta consultada

**Objetivo:** Proteger dados da conta consultada.

**Origem:** CA #34641. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `user:profile` (GET) e menu da sessão. Os atalhos sociais ainda estão pendentes na baseline.

**Pré-condições e dados:** Contas A e B ativas com vínculos em direções distintas, conta C sem vínculos, conta D inativa e ID inexistente. Manter e-mails diferentes e dados pessoais de B para detectar vazamento.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Com a sessão da variação, abrir o perfil de B e verificar a resposta e o conteúdo protegido. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Sessão A consulta conta ativa B | Ocultar e-mail e CPF de B. |
| V02 | Visitante direto no perfil de B | Solicitar autenticação. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

## US #31097 — Consulta de perfil próprio com seguindo e seguidores

**Estado no OpenProject:** `New`; CAs compartilhados #34639 e #34641. **Tarefas:** #34606–#34608.

### SPEC-S3-US31097-CA34638 — Consultar totais e atalhos do próprio perfil

**Objetivo:** Consultar totais e atalhos do próprio perfil.

**Origem:** CA #34638. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `user:profile` (GET) e menu da sessão. Os atalhos sociais ainda estão pendentes na baseline.

**Pré-condições e dados:** Contas A e B ativas com vínculos em direções distintas, conta C sem vínculos, conta D inativa e ID inexistente. Manter e-mails diferentes e dados pessoais de B para detectar vazamento.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o perfil da sessão e inspecionar o total ou seguir o atalho descrito na variação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Perfil próprio com um seguidor existente | Exibir Seguidores e a contagem da própria conta. |
| V02 | Atalhos de seguidores e contas seguidas no perfil próprio | Abrir a lista da direção correspondente. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

## Melhoria #34306 — Consulta do próprio perfil pela aplicação

**Estado no OpenProject:** `Confirmed`; tarefas e CAs em `New`; CA compartilhado #34641. **Tarefas:** #34624–#34626.

### TC-S3-MEL34306-CA34640 — Abrir Meu perfil pela aplicação

**Objetivo:** Abrir Meu perfil pela aplicação.

**Origem:** CA #34640. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `user:profile` (GET) e menu da sessão. Os atalhos sociais ainda estão pendentes na baseline.

**Pré-condições e dados:** Contas A e B ativas com vínculos em direções distintas, conta C sem vínculos, conta D inativa e ID inexistente. Manter e-mails diferentes e dados pessoais de B para detectar vazamento.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir uma página da aplicação e consultar Meu perfil no menu da sessão ou usar o atalho quando disponível. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Menu Meu perfil em uma página autenticada | Apresentar os dados da sessão e exigir autenticação sem sessão. |
| V02 | Navegar para a própria tela de perfil pelo menu | Abrir o perfil da sessão pelo atalho Meu perfil. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Aguardando a implementação das variações bloqueadas.
