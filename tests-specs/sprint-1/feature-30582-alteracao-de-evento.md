# Sprint 1 — Feature #30582: Alteração de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31135 — Alteração de evento

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** DADO que o usuário esteja autenticado, seja do tipo organização e seja um organizador de um evento QUANDO acessar a página de alteração de um evento ENTÃO o sistema deve pedir confirmação e depois de confirmar o evento deve ser alterado no banco de dados.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31218 | [front] Criar formulário de alteração de evento | Sprint 1 |
| #31219 | [back] Criar rota de alteração de evento | Sprint 1 |
| #31220 | [front] Criar botão de salvar e sair | Sprint 1 |
| #31221 | [front] Criar botão de salvar e continuar editando | Sprint 1 |
| #32086 | [back] Criar modelo de usuário | Sprint 1 |
| #32087 | [back] Criar modelo de organização | Sprint 1 |
| #32088 | [back] Criar modelo de voluntário | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31201 — CA01 - A tela de alteração deve seguir o layout e conter os campos do protótipo BASE | — | Sprint 1 | Especificado abaixo |
| #31204 — CA03 - O usuário deve poder salvar e sair da tela | Deve haver um botão específico para isso. | Sprint 1 | Especificado abaixo |
| #31205 — CA04 - O usuário deve poder salvar e continuar editando | Deve haver um botão específico para isso. | Sprint 1 | Especificado abaixo |
| #31208 — CA05 - O campo de data deve mostrar um calendário para o usuário poder escolher visualmente | — | Sprint 1 | Especificado abaixo |
| #31210 — CA06 - Usuário deve ser informado que a duração é em horas | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31135-CA31201 — Conferir formulário com o protótipo de referência

**Objetivo:** Conferir formulário com o protótipo de referência.

**Origem:** CA #31201. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; protótipo original disponibilizado; para alteração, Mutirão já cadastrado. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o formulário de cadastro ou alteração correspondente à US. | O formulário é apresentado; na alteração os valores existentes estão preenchidos. |
| 2 | Comparar campos, disposição e ações com o protótipo da fonte. | Os elementos correspondem ao protótipo aprovado. |

**Observação:** Os exports contêm apenas referências aos anexos 2079 (cadastro) e 2038 (alteração). Sem os anexos, a comparação visual deve ser reportada como Bloqueado.

### TC-S1-US31135-CA31204 — Salvar alteração e sair para os detalhes

**Objetivo:** Salvar alteração e sair para os detalhes.

**Origem:** CA #31204. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão existente. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Alterar a descrição para Limpeza ampliada e acionar Salvar e sair. | A alteração é salva e os detalhes do evento são abertos. |
| 2 | Reabrir a consulta do evento. | A nova descrição permanece persistida. |

### TC-S1-US31135-CA31205 — Salvar alteração e continuar editando

**Objetivo:** Salvar alteração e continuar editando.

**Origem:** CA #31205. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão existente. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Alterar a descrição e acionar Salvar e continuar editando. | A alteração é salva e o formulário do mesmo evento é reapresentado. |
| 2 | Conferir os dados e realizar uma segunda alteração. | Os dados salvos são mantidos e o mesmo evento pode continuar sendo editado. |

### TC-S1-US31135-CA31208 — Selecionar data pelo calendário visual

**Objetivo:** Selecionar data pelo calendário visual.

**Origem:** CA #31208. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; formulário de cadastro ou alteração aberto em navegador com seletor de data. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar o campo de data e escolher D+7 às 09:00 pelo seletor visual. | O calendário/seletor permite escolher a data. |
| 2 | Conferir o valor do campo e salvar dados válidos. | A data escolhida é mantida no campo e no evento salvo. |

### TC-S1-US31135-CA31210 — Indicar duração em horas

**Objetivo:** Indicar duração em horas.

**Origem:** CA #31210. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; formulário de cadastro ou alteração aberto. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Localizar o campo de duração. | O formulário informa explicitamente a unidade em horas. |
| 2 | Informar 2 e salvar um evento válido. | A duração persistida corresponde a 2 horas. |
## US #31243 — Redirecionamento para alteração a partir de listagem

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Low`.

**Descrição da US:** DADO que o usuário esteja autenticado, seja do tipo organização e seja um organizador de um evento QUANDO acessar a listagem de seus eventos e clicar no botão de alteração ENTÃO deve ser redirecionado para o formulário de alteração

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31248 | [front] Adicionar botão de redirecionamento para alteração à listagem | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31244 — CA07 - Usuário deve conseguir ser redirecionado para alteração a partir de listagem de eventos | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31243-CA31244 — Abrir alteração pela listagem da organização

**Objetivo:** Abrir alteração pela listagem da organização.

**Origem:** CA #31244. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão listado em Meus eventos. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Alterar na linha de Mutirão. | O formulário de alteração é aberto. |
| 2 | Conferir os campos carregados. | Os dados são de Mutirão e permitem sua edição. |
## US #31247 — Redirecionamento para alteração a partir de consulta específica

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Low`.

**Descrição da US:** DADO que o usuário esteja autenticado, seja do tipo organização e seja um organizador de um evento QUANDO acessar um de seus eventos e clicar no botão de alteração ENTÃO deve ser redirecionado para o formulário de alteração

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31249 | [front] Adicionar botão de redirecionamento para alteração à consulta específica | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31245 — CA08 - Usuário deve conseguir ser redirecionado para alteração a partir de consulta específica | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31247-CA31245 — Abrir alteração pelos detalhes do evento

**Objetivo:** Abrir alteração pelos detalhes do evento.

**Origem:** CA #31245. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; detalhes de Mutirão abertos. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Alterar nos detalhes. | O formulário de alteração é aberto. |
| 2 | Conferir os campos carregados. | Os dados são do evento consultado e permitem sua edição. |
