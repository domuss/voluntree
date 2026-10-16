# Sprint 1 — Feature #30577: Cadastro de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32113 — Cadastro básico de evento

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `High`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31227 | [back] Criar modelo de evento | Sprint 1 |
| #32156 | [back] Criar arquivo de modelo (subtarefa de #31227) | Sprint 1 |
| #32157 | [back] Gerar e aplicar migration (subtarefa de #31227) | Sprint 1 |
| #32158 | [back] Registrar evento no admin | Sprint 1 |
| #32159 | [back] Criar validação de data futura | Sprint 1 |
| #32162 | [front] Criar template do formulário de criação | Sprint 1 |
| #32163 | [back] Criar view do formulário de criação | Sprint 1 |
| #32166 | [front] Criar base.html para layout básico com sidebar | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32128 — CA01 - O layout da tela de cadastro deve seguir o protótipo | — | Sprint 1 | Especificado abaixo |
| #32129 — CA02 - O usuário deve poder salvar e continuar criando eventos | — | Sprint 2 | Referência; fora da aceitação desta sprint |
| #32130 — CA03 - O usuário deve poder salvar e sair para a listagem de seus eventos | — | Sprint 1 | Especificado abaixo |
| #32138 — CA04 - O campo de data deve mostrar um calendário para o usuário poder escolher visualmente | — | Sprint 1 | Especificado abaixo |
| #32139 — CA05 - Usuário deve ser informado que a duração é em horas | — | Sprint 1 | Especificado abaixo |


### TC-S1-US32113-CA32128 — Conferir formulário com o protótipo de referência

**Objetivo:** Conferir formulário com o protótipo de referência.

**Origem:** CA #32128. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; protótipo original disponibilizado; para alteração, Mutirão já cadastrado. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o formulário de cadastro ou alteração correspondente à US. | O formulário é apresentado; na alteração os valores existentes estão preenchidos. |
| 2 | Comparar campos, disposição e ações com o protótipo da fonte. | Os elementos correspondem ao protótipo aprovado. |

**Observação:** Os exports contêm apenas referências aos anexos 2079 (cadastro) e 2038 (alteração). Sem os anexos, a comparação visual deve ser reportada como Bloqueado.

### TC-S1-US32113-CA32130 — Salvar novo evento e sair para Meus eventos

**Objetivo:** Salvar novo evento e sair para Meus eventos.

**Origem:** CA #32130. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; dados válidos de novo Mutirão (D+7, 10 vagas, duração 2h, Praça Central). D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Preencher o formulário e acionar Salvar e sair. | O evento é salvo e a navegação segue para Meus eventos. |
| 2 | Conferir a presença do evento recém-criado. | Mutirão consta da listagem da organização. |

### TC-S1-US32113-CA32138 — Selecionar data pelo calendário visual

**Objetivo:** Selecionar data pelo calendário visual.

**Origem:** CA #32138. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; formulário de cadastro ou alteração aberto em navegador com seletor de data. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar o campo de data e escolher D+7 às 09:00 pelo seletor visual. | O calendário/seletor permite escolher a data. |
| 2 | Conferir o valor do campo e salvar dados válidos. | A data escolhida é mantida no campo e no evento salvo. |

### TC-S1-US32113-CA32139 — Indicar duração em horas

**Objetivo:** Indicar duração em horas.

**Origem:** CA #32139. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; formulário de cadastro ou alteração aberto. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Localizar o campo de duração. | O formulário informa explicitamente a unidade em horas. |
| 2 | Informar 2 e salvar um evento válido. | A duração persistida corresponde a 2 horas. |

### TC-S1-US32113-data-passada — Rejeitar evento com data passada

**Objetivo:** Rejeitar evento com data passada.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; demais dados do evento válidos. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar o cadastro com data D−1. | O formulário informa erro no campo de data. |
| 2 | Consultar os eventos cadastrados. | O evento inválido não foi criado. |

**Observação:** Derivado da tarefa 32159, sem criar um novo CA.
