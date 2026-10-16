# Sprint 1 — Feature #30421: Exclusão do perfil

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31101 — Exclusão do perfil

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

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

**Origem:** CA #32192. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; Clara ativa com perfil de voluntária existente. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Selecionar Clara, solicitar desativação e confirmar. | A operação de desativação é concluída. |
| 2 | Consultar novamente usuário e perfil. | O usuário está inativo e os registros de usuário e perfil continuam existentes. |

### TC-S1-US31101-CA32193 — Ocultar e impedir exclusão física pelo admin

**Objetivo:** Ocultar e impedir exclusão física pelo admin.

**Origem:** CA #32193. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; Clara cadastrada. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar as ações da lista e a página do usuário. | O admin não oferece exclusão física do usuário. |
| 2 | Tentar a ação de exclusão física pela URL/POST administrativa. | A exclusão é recusada e o usuário permanece cadastrado. |

### TC-S1-US31101-CA32194 — Solicitar confirmação da desativação

**Objetivo:** Solicitar confirmação da desativação.

**Origem:** CA #32194. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; Clara ativa. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar desativação de Clara. | Uma confirmação é apresentada; Clara ainda está ativa. |
| 2 | Cancelar a operação e reconsultar Clara. | Clara permanece ativa. |
| 3 | Solicitar novamente e confirmar. | Clara passa a inativa somente após a confirmação. |

### TC-S1-US31101-CA32195 — Impedir acesso de usuário desativado

**Objetivo:** Impedir acesso de usuário desativado.

**Origem:** CA #32195. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara ativa com credenciais válidas e sessão aberta; administrador em sessão independente. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Desativar Clara pela sessão administrativa. | Clara é marcada como inativa. |
| 2 | Tentar novo login como Clara e acessar uma rota restrita na sessão anterior. | As credenciais da conta inativa não autenticam e a sessão anterior não mantém acesso restrito. |

### TC-S1-US31101-CA32196 — Reativar perfil desativado

**Objetivo:** Reativar perfil desativado.

**Origem:** CA #32196. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; Clara inativa com senha conhecida. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Executar a ação de reativar Clara. | O usuário passa a ativo. |
| 2 | Entrar como Clara usando suas credenciais. | O acesso é restabelecido e o perfil original permanece vinculado. |
