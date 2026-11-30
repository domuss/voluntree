# Sprint 3 — Feature #30577: Cadastro de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#arthur-araújo)

**Classificação:** especificação funcional de aceitação. **Responsável:** Arthur Araújo. **Fonte:** export do OpenProject de 30/11/2026, pp. 4–5, 8–11 e 14.

A melhoria #33376 já consta da [especificação da Sprint 2](../sprint-2/feature-30577-cadastro-de-evento.md).

A atribuição de Arthur consta nas tarefas do pacote.

## US #34940 — Seleção de organizadores sem a organização autenticada nos formulários de evento

**Estado no OpenProject:** `Closed`; melhoria #33376 em `Confirmed`. **Tarefas:** #34943–#34946.

### SPEC-S3-MEL33376-organizacao-na-selecao — Omitir a organização autenticada das opções e preservar o vínculo

**Objetivo:** Omitir a organização autenticada das opções e preservar o vínculo.

**Origem:** Melhoria #33376 e US #34940. **Classificação:** funcional de aceitação / confirmação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:create_event` e `event:edit_event` (GET/POST).

**Pré-condições e dados:** Casa Amiga autenticada e Vizinha elegível como organizadora. Para a edição, preparar evento já vinculado à Casa Amiga.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o formulário, conferir as opções, selecionar Vizinha, salvar e reconsultar as organizações vinculadas. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Criação com outra ONG elegível | Omitir a ONG autenticada das opções e vinculá-la junto à ONG selecionada ao criar. |
| V02 | Edição com outra ONG selecionada | Omitir a ONG autenticada das opções e preservar seu vínculo ao salvar. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
