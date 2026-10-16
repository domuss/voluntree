# Sprint 1 — Feature #30909: Consulta de perfil de usuário

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31092 — Consulta básica de perfil de outro usuário

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32175 | [back] Configurar list_display (nome, e-mail, tipo, ativo) | Sprint 1 |
| #32177 | [back] Configurar list_filter por tipo e por situação | Sprint 1 |
| #32178 | [back] Configurar search_fields por nome e e-mail | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32179 — CA01 - Deve ser possível consultar os dados de um usuário pelo admin | — | Sprint 1 | Especificado abaixo |
| #32180 — CA02 - A listagem deve exibir nome, e-mail, tipo e se está ativo | — | Sprint 1 | Especificado abaixo |
| #32181 — CA03 - Deve ser possível filtrar por tipo e por situação, e buscar por nome ou e-mail | — | Sprint 1 | Especificado abaixo |
| #32182 — CA04 - A senha não deve ser exibida em texto legível | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31092-CA32179 — Consultar usuário no admin

**Objetivo:** Consultar usuário no admin.

**Origem:** CA #32179. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; usuário Clara cadastrado. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a administração de usuários e selecionar Clara. | A página de consulta de Clara é aberta. |
| 2 | Conferir os dados apresentados com o cadastro preparado. | Os dados pertencem ao usuário selecionado. |

### TC-S1-US31092-CA32180 — Exibir colunas da listagem administrativa

**Objetivo:** Exibir colunas da listagem administrativa.

**Origem:** CA #32180. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; Clara voluntária ativa e ONG Casa Amiga inativa cadastradas. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem administrativa de usuários. | A listagem de usuários é apresentada. |
| 2 | Conferir nome, e-mail, tipo e situação nas duas linhas. | Cada linha identifica corretamente os quatro atributos do respectivo usuário. |

### SPEC-S1-US31092-CA32181 — Filtrar e buscar usuários no admin

**Objetivo:** Filtrar e buscar usuários no admin.

**Origem:** CA #32181. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; Clara (clara@example.com, voluntária ativa) e Casa Amiga (ong@example.com, organização inativa) cadastradas. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem e aplicar somente a entrada da variação. | A busca ou o filtro é aplicado sem erro. |
| 2 | Comparar as linhas com o conjunto esperado da variação. | Apenas os usuários correspondentes são exibidos. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Tipo = voluntário | Clara |
| V02 | Tipo = organização | Casa Amiga |
| V03 | Situação = ativo | Clara |
| V04 | Situação = inativo | Casa Amiga |
| V05 | Busca = Clara | Clara |
| V06 | Busca = clara@example.com | Clara |
| V07 | Tipo = organização; situação = inativo | Casa Amiga |

### TC-S1-US31092-CA32182 — Preservar sigilo da senha na consulta

**Objetivo:** Preservar sigilo da senha na consulta.

**Origem:** CA #32182. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Administrador autenticado; Clara cadastrada com senha conhecida apenas para o teste. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir listagem e detalhes administrativos de Clara. | As páginas de consulta são exibidas. |
| 2 | Inspecionar os campos e o HTML retornado. | A senha em texto legível não aparece nas páginas. |
## US #31093 — Consulta de perfil próprio

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32171 | [back] Criar UserAdmin customizado em user/admin.py | Sprint 1 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.

### Pendência de especificação

Não há descrição funcional nem CAs suficientes para definir passos e resultado esperado sem inventar requisitos. Registrar definição pendente; esta US não pode ser aprovada por testes até completar a fonte. Não há caso executável criado para esta lacuna.
