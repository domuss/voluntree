# Sprint 2 — Feature #30577: Cadastro de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32210 — Cadastro melhorado de evento

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Normal`.

**Descrição da US:** DADO que um usuário organização cadastra um evento QUANDO clicar no botão de salvar e continuar criando e/ou evento for criado no sistema ENTÃO evento deve receber a dita organização automaticamente como parte de suas organizadoras e/ou o usuário deve ser redirecionado ao formulário esvaziado para continuar criando eventos

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32167 | [back] Adicionar organização autenticada automaticamente como organizadora | Sprint 2 |
| #32623 | [front] Adicionar botão de salvar e continuar criando | Sprint 2 |
| #32624 | [back] Criar lógica de salvar e voltar para o formulário vazio | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32129 — CA02 - O usuário deve poder salvar e continuar criando eventos | — | Sprint 2 | Especificado abaixo |
| #32211 — CA06 - A organização deve fazer parte da lista de organizadores do evento automaticamente | — | Sprint 2 | Especificado abaixo |


### TC-S2-US32210-CA32129 — Salvar evento e continuar criando

**Objetivo:** Salvar evento e continuar criando.

**Origem:** CA #32129. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG Casa Amiga autenticada; novo Mutirão com descrição Limpeza, local Praça Central, D+7 às 09:00, 10 vagas e duração 2 horas. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Preencher os dados e acionar Salvar e continuar criando. | O evento é salvo e um formulário de criação vazio é apresentado. |
| 2 | Consultar o evento salvo e cadastrar outro evento com título distinto. | O primeiro evento permanece persistido e é possível criar o próximo sem editar o anterior. |

### TC-S2-US32210-CA32211 — Associar automaticamente a organização criadora

**Objetivo:** Associar automaticamente a organização criadora.

**Origem:** CA #32211. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG Casa Amiga autenticada; dados válidos de novo Mutirão. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Criar Mutirão sem selecionar manualmente Casa Amiga como organizadora. | O cadastro é concluído. |
| 2 | Consultar os organizadores e Meus eventos. | Casa Amiga está associada ao evento e consegue consultá-lo na própria listagem. |
