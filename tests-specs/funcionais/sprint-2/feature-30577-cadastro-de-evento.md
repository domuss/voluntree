# Sprint 2 — Feature #30577: Cadastro de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #32210 — Cadastro melhorado de evento

**Fonte:** Version `Sprint 2`; status `Closed`.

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

**Origem:** CA #32129. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:create_event`; métodos `GET/POST`.

**Pré-condições e dados:** ONG Casa Amiga autenticada; novo Mutirão com descrição Limpeza, local Praça Central, D+7 às 09:00, 10 vagas e duração 2 horas. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Preencher os dados e acionar Salvar e continuar criando. | O evento é salvo e um formulário de criação vazio é apresentado. |
| 2 | Consultar o evento salvo e cadastrar outro evento com título distinto. | O primeiro evento permanece persistido e é possível criar o próximo sem editar o anterior. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_gestao).

### TC-S2-US32210-CA32211 — Associar automaticamente a organização criadora

**Objetivo:** Associar automaticamente a organização criadora.

**Origem:** CA #32211. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:create_event`; métodos `GET/POST`.

**Pré-condições e dados:** ONG Casa Amiga autenticada; dados válidos de novo Mutirão. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Criar Mutirão sem selecionar manualmente Casa Amiga como organizadora. | O cadastro é concluído. |
| 2 | Consultar os organizadores e Meus eventos. | Casa Amiga está associada ao evento e consegue consultá-lo na própria listagem. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_gestao).

## Complementos da revisão de 21/10/2026

### SPEC-S2-BUG33365-preservar-organizadores — Preservar vínculos ao editar evento

**Objetivo:** Preservar vínculos ao editar evento.

**Origem:** Bug #33365. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `event:edit_event`; métodos `GET/POST`.

**Pré-condições e dados:** Mutirão pertence a Casa Amiga e Vizinha; Casa Amiga autenticada; organizar snapshot do conjunto de IDs. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Editar somente descrição usando a variação de ação. | Evento é salvo sem alterar automaticamente suas organizadoras. |
| 2 | Reconsultar o conjunto de IDs e a quantidade de eventos. | Continua exatamente Casa Amiga + Vizinha, sem duplicidade, sem inclusão de terceiros e sem novo evento. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Salvar e sair | Mesmo conjunto de organizadoras |
| V02 | Salvar e continuar editando | Mesmo conjunto de organizadoras |

**Regra/limite:** D13: preservar a organização autenticada já associada; não adicionar automaticamente qualquer organização durante edição. Criar outro evento é ação distinta.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_gestao).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.

### SPEC-S2-MEL33376-organizacao-na-selecao — Omitir organização atual da seleção e preservar vínculo

**Objetivo:** Omitir organização atual da seleção e preservar vínculo.

**Origem:** Melhoria #33376. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `event:create_event`; métodos `GET/POST`.

**Pré-condições e dados:** Casa Amiga autenticada; Vizinha elegível; para edição, evento já pertence às duas. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o formulário da variação e inspecionar opções de organizadoras. | Casa Amiga não é uma opção selecionável; Vizinha continua disponível. |
| 2 | Salvar dados válidos e consultar as associações. | Casa Amiga continua vinculada automaticamente na criação ou preservada na edição; selecionar outras organizações funciona sem duplicar vínculos. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Criação | Ocultar Casa Amiga; vinculá-la ao criar |
| V02 | Edição | Ocultar Casa Amiga; preservar vínculo existente |

**Regra/limite:** Melhoria em Confirmed: especificação prevista, ainda sem confirmação de implementação. D13 é a referência aprovada.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_gestao).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.
