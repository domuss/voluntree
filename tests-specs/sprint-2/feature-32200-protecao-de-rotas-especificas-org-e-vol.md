# Sprint 2 — Feature #32200: Proteção de rotas específicas (org e vol)

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32209 — Proteção de rotas específicas

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Normal`.

**Descrição da US:** DADO que entro no sistema com tipo de usuário X (organização/voluntário) QUANDO acessar páginas de tipo de usuário Y ENTÃO o sistema não deve permitir meu acesso \---------------------------------------------------------------------------------------------------- DADO que entro no sistema com tipo de usuário X (organização/voluntário) QUANDO acessar páginas com links ENTÃO o sistema deve exibir apenas links para as rotas que tenho acesso

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32681 | [front] Adicionar condicional nos links do template | Sprint 2 |
| #32682 | [back] Criar Mixin de proteção de rota de voluntário e adicionar as views relacionadas — Já estava implementado | Sprint 2 |
| #32683 | [back] Criar Mixin de proteção de rota de organização e adicionar as views relacionadas | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32204 — CA01 - Rotas de voluntário não devem ser acessíveis por organização | — | Sprint 2 | Especificado abaixo |
| #32205 — CA02 - Rotas de organização não devem ser acessíveis por voluntário | — | Sprint 2 | Especificado abaixo |
| #32207 — CA03 - A sidebar deve exibir apenas os links específicos disponíveis para o tipo do usuário | — | Sprint 2 | Especificado abaixo |


### SPEC-S2-US32209-CA32204 — Recusar organização em rotas de voluntário

**Objetivo:** Recusar organização em rotas de voluntário.

**Origem:** CA #32204. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; evento Mutirão existente. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar a rota e o método da variação como organização. | O acesso é recusado. |
| 2 | Consultar inscrições e dados do evento. | A tentativa não criou, cancelou nem alterou inscrição de voluntário. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | POST inscrição | Acesso recusado |
| V02 | POST cancelamento | Acesso recusado |
| V03 | GET minhas inscrições | Acesso recusado |
| V04 | GET QRCode | Acesso recusado |

### SPEC-S2-US32209-CA32205 — Recusar voluntário em rotas de organização

**Objetivo:** Recusar voluntário em rotas de organização.

**Origem:** CA #32205. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara voluntária autenticada; evento Mutirão de outra organização existente. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar a rota e o método da variação como voluntária. | O acesso é recusado. |
| 2 | Consultar o evento e suas inscrições. | A tentativa não alterou eventos nem credenciou voluntários. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | GET/POST cadastro de evento | Acesso recusado |
| V02 | GET/POST alteração de evento | Acesso recusado |
| V03 | GET/DELETE exclusão de evento | Acesso recusado |
| V04 | GET Meus eventos | Acesso recusado |
| V05 | GET/POST credenciamento | Acesso recusado |

### SPEC-S2-US32209-CA32207 — Apresentar links conforme o tipo de usuário

**Objetivo:** Apresentar links conforme o tipo de usuário.

**Origem:** CA #32207. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Sessões independentes para ONG e voluntária; mesmas páginas compartilhadas disponíveis. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir home, listagem de eventos e feed com o perfil da variação. | As páginas compartilhadas são apresentadas. |
| 2 | Conferir a sidebar em cada página. | Somente os links específicos permitidos ao perfil são exibidos. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Organização | Gestão e Meus eventos; sem Minhas inscrições |
| V02 | Voluntário | Minhas inscrições; sem gestão de eventos |
