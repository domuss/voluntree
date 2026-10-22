# Sprint 1 — Feature #30902: Encerramento de sessão

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31136 — Encerramento de sessão

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** DADO que um usuário esteja com sessão ativa QUANDO clicar no botaro de logout ENTÃO o sistema deve desligar sua sessão e ele irá ser redirecionado para a página de login

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32110 | [front] Adicionar ação de sair ao template base — Colocar no sidebar na mesma div que fica o icone de usuario. | Sprint 1 |
| #32390 | [back] Criar View de logout — View de classe do próprio django. | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32111 — CA01 - O usuário autenticado deve conseguir encerrar a sessão | — | Sprint 1 | Especificado abaixo |
| #32112 — CA02 - Após encerrar, não deve conseguir acessar páginas restritas | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31136-CA32111 — Encerrar sessão autenticada

**Objetivo:** Encerrar sessão autenticada.

**Origem:** CA #32111. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:logout`; métodos `POST`.

**Pré-condições e dados:** Clara autenticada em uma página do sistema. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Sair. | A sessão é encerrada e a tela de login é apresentada. |
| 2 | Recarregar a página de login. | A sessão de Clara não é restabelecida automaticamente. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#autenticacao).

### TC-S1-US31136-CA32112 — Impedir acesso restrito após logout

**Objetivo:** Impedir acesso restrito após logout.

**Origem:** CA #32112. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:logout`; métodos `POST`.

**Pré-condições e dados:** Clara autenticada; rota privada de inscrições previamente acessada. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Encerrar a sessão. | O logout é concluído. |
| 2 | Acessar diretamente a rota privada anteriormente aberta. | O conteúdo restrito não é disponibilizado sem nova autenticação. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#autenticacao).
