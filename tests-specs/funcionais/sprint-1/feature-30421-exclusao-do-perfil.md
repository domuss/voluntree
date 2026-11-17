# Sprint 1 — Feature #30421: Exclusão do perfil

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31101 — Exclusão do perfil

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32189 | [back] Desabilitar exclusão física de usuário no admin | Sprint 1 |
| #32190 | [back] Criar admin action de desativar usuário | Sprint 1 |
| #32191 | [back] Criar admin action de reativar usuário | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32192 — CA01 - A exclusão de perfil deve ser lógica, marcando o usuário como inativo | — | Sprint 1 | Especificado abaixo |
| #32193 — CA02 - O admin não deve oferecer a opção de excluir usuário fisicamente | — | Sprint 1 | Especificado abaixo |
| #32194 — CA03 - O admin deve pedir confirmação antes de desativar | — | Sprint 1 | Especificado abaixo |
| #32195 — CA04 - Um usuário desativado não deve conseguir acessar o sistema | — | Sprint 1 | Especificado abaixo |
| #32196 — CA05 - Deve ser possível reativar um usuário desativado | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31101-CA32192 — Desativar perfil sem exclusão física

**Objetivo:** Desativar perfil sem exclusão física.

**Origem:** CA #32192. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; Clara ativa com perfil de voluntária existente. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Selecionar Clara, solicitar desativação e confirmar. | A operação de desativação é concluída. |
| 2 | Consultar novamente usuário e perfil. | O usuário está inativo e os registros de usuário e perfil continuam existentes. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

### TC-S1-US31101-CA32193 — Ocultar e impedir exclusão física pelo admin

**Objetivo:** Ocultar e impedir exclusão física pelo admin.

**Origem:** CA #32193. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; Clara cadastrada. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar as ações da lista e a página do usuário. | O admin não oferece exclusão física do usuário. |
| 2 | Tentar a ação de exclusão física pela URL/POST administrativa. | A exclusão é recusada e o usuário permanece cadastrado. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

### TC-S1-US31101-CA32194 — Solicitar confirmação da desativação

**Objetivo:** Solicitar confirmação da desativação.

**Origem:** CA #32194. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; Clara ativa. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar desativação de Clara. | Uma confirmação é apresentada; Clara ainda está ativa. |
| 2 | Cancelar a operação e reconsultar Clara. | Clara permanece ativa. |
| 3 | Solicitar novamente e confirmar. | Clara passa a inativa somente após a confirmação. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

### TC-S1-US31101-CA32195 — Impedir acesso de usuário desativado

**Objetivo:** Impedir acesso de usuário desativado.

**Origem:** CA #32195. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Clara ativa com credenciais válidas e sessão aberta; administrador em sessão independente. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Desativar Clara pela sessão administrativa. | Clara é marcada como inativa. |
| 2 | Tentar novo login como Clara e acessar uma rota restrita na sessão anterior. | As credenciais da conta inativa não autenticam e a sessão anterior não mantém acesso restrito. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

### TC-S1-US31101-CA32196 — Reativar perfil desativado

**Objetivo:** Reativar perfil desativado.

**Origem:** CA #32196. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; Clara inativa com senha conhecida. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Executar a ação de reativar Clara. | O usuário passa a ativo. |
| 2 | Entrar como Clara usando suas credenciais. | O acesso é restabelecido e o perfil original permanece vinculado. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).
