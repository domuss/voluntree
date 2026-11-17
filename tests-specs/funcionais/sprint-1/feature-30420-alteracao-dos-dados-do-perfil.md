# Sprint 1 — Feature #30420: Alteração dos dados do perfil

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31100 — Alteração dos dados do perfil

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32183 | [back] Definir fieldsets e campos editáveis no UserAdmin | Sprint 1 |
| #32184 | [back] Tornar o tipo de usuário readonly após a criação | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32185 — CA01 - Deve ser possível alterar os dados do perfil pelo admin | — | Sprint 3 | Referência; fora da aceitação desta sprint |
| #32186 — CA02 - O sistema não deve permitir e-mail já usado por outro usuário | — | Sprint 3 | Referência; fora da aceitação desta sprint |
| #32187 — CA03 - O tipo de usuário não deve poder ser alterado após a criação | — | Sprint 3 | Referência; fora da aceitação desta sprint |
| #32188 — CA04 - Após salvar, o admin deve confirmar a alteração | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31100-CA32188 — Confirmar alteração do perfil no admin

**Objetivo:** Confirmar alteração do perfil no admin.

**Origem:** CA #32188. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; usuário Clara existente. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Editar o nome de Clara para Clara Atualizada e salvar. | O admin confirma a alteração por mensagem. |
| 2 | Reabrir o cadastro. | O nome alterado permanece salvo. |

**Regra/limite:** Os CAs 32185, 32186 e 32187 estão na Sprint 3; não integram a aceitação desta sprint.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).
