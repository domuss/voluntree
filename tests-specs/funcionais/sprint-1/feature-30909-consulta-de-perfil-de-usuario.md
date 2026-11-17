# Sprint 1 — Feature #30909: Consulta de perfil de usuário

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31092 — Consulta básica de perfil de outro usuário

**Fonte:** Version `Sprint 1`; status `Closed`.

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

**Origem:** CA #32179. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; usuário Clara cadastrado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a administração de usuários e selecionar Clara. | A página de consulta de Clara é aberta. |
| 2 | Conferir os dados apresentados com o cadastro preparado. | Os dados pertencem ao usuário selecionado. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

### TC-S1-US31092-CA32180 — Exibir colunas da listagem administrativa

**Objetivo:** Exibir colunas da listagem administrativa.

**Origem:** CA #32180. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; Clara voluntária ativa e ONG Casa Amiga inativa cadastradas. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem administrativa de usuários. | A listagem de usuários é apresentada. |
| 2 | Conferir nome, e-mail, tipo e situação nas duas linhas. | Cada linha identifica corretamente os quatro atributos do respectivo usuário. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

### SPEC-S1-US31092-CA32181 — Filtrar e buscar usuários no admin

**Objetivo:** Filtrar e buscar usuários no admin.

**Origem:** CA #32181. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Criar somente Administradora (ativa, sem perfil), Clara (clara@example.com, voluntária ativa) e Casa Amiga (ong@example.com, organização inativa); autenticar Administradora. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a listagem e aplicar somente a entrada da variação. | A busca ou o filtro é aplicado sem erro. |
| 2 | Comparar as linhas com o conjunto esperado da variação. | Apenas os usuários correspondentes são exibidos. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Tipo = voluntário | Clara |
| V02 | Tipo = organização | Casa Amiga |
| V03 | Situação = ativo | Administradora e Clara |
| V04 | Situação = inativo | Casa Amiga |
| V05 | Busca = Clara | Clara |
| V06 | Busca = clara@example.com | Clara |
| V07 | Tipo = organização; situação = inativo | Casa Amiga |

**Regra/limite:** Comparar conjuntos sem exigir ordem. A conta administradora ativa também deve aparecer no filtro de ativos; não a omitir dos dados esperados.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

### TC-S1-US31092-CA32182 — Preservar sigilo da senha na consulta

**Objetivo:** Preservar sigilo da senha na consulta.

**Origem:** CA #32182. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `admin:user_user_changelist / admin:user_user_change / admin:user_user_add`; métodos `GET/POST`.

**Pré-condições e dados:** Administrador autenticado; Clara cadastrada com senha conhecida apenas para o teste. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir listagem e detalhes administrativos de Clara. | As páginas de consulta são exibidas. |
| 2 | Inspecionar os campos e o HTML retornado. | A senha em texto legível não aparece nas páginas. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#admin).

## US #31093 — Consulta de perfil próprio

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32171 | [back] Criar UserAdmin customizado em user/admin.py | Sprint 1 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D23.

### TC-S1-US31093-perfil-proprio — Consultar a própria conta com campos mínimos

**Objetivo:** Consultar a própria conta com campos mínimos.

**Origem:** US #31093 + D23; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30909. **US:** #31093.

**Contrato HTTP:** `user:profile`; métodos `GET`.

**Pré-condições e dados:** CLARA e CASA ativas; executar em sessões independentes. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o próprio perfil pelo menu autenticado, primeiro como Clara e depois como Casa. | Nome, @username e tipo correspondem ao próprio ator; não há botão de seguir a si. |
| 2 | Inspecionar o conteúdo da seção de perfil e repetir com name vazio. | A seção não expõe e-mail, CPF, CNPJ ou senha; name vazio usa username. Não existe edição neste contrato. |

**Regra/limite:** D23: contrato aprovado nesta conversa. Verificar a seção de perfil; não confundir dados de outros componentes do layout com campos expostos pelo perfil.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#perfil).

### SPEC-S1-US31093-acesso — Exigir sessão e conta ativa na consulta de perfil

**Objetivo:** Exigir sessão e conta ativa na consulta de perfil.

**Origem:** US #31093 + D23; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30909. **US:** #31093.

**Contrato HTTP:** `user:profile`; métodos `GET`.

**Pré-condições e dados:** Conta alvo ativa, inativa ou inexistente conforme a variação. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar user:profile com o ator e alvo da variação. | A resposta respeita sessão e existência/atividade da conta. |
| 2 | Conferir resposta e persistência. | Nenhum dado privado é retornado nas recusas e nenhuma conta é alterada. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Anônimo; alvo ativo | 302 para login |
| V02 | Autenticado; alvo inexistente | 404 |
| V03 | Autenticado; alvo inativo | 404 |

**Regra/limite:** D23: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP. [Contrato](../README.md#perfil).
