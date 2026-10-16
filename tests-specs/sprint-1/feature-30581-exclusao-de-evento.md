# Sprint 1 — Feature #30581: Exclusão de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31241 — Exclusão desprotegida de evento

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** DADO que o usuário esteja autenticado, seja do tipo organização e seja o principal ou único organizador de um evento QUANDO acessar o evento específico e clicar no botão de exclusão do evento ENTÃO o sistema deve pedir confirmação e depois de confirmar o evento deve ser apagado do banco de dados.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31222 | [front] Criar view de deleção de evento | Sprint 1 |
| #31223 | [front] Criar mensagem de presença de inscritos no evento na tela de confirmação — Vai funcionar só no template, adiciona um checkbox que quando false não deixa clicar em enviar. | Sprint 1 |
| #31234 | [front] Adicionar botão de exclusão de evento a listagem de meus eventos | Sprint 1 |
| #31236 | [back] Criar lógica de exclusão de evento | Sprint 1 |
| #31242 | [front] Adicionar botão de exclusão na tela de detalhes | Sprint 1 |
| #32170 | [back] Adicionar middleware de _method | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31198 — CA02 - O usuário deve confirmar num modal a exclusão antes de ela acontecer | — | Sprint 1 | Especificado abaixo |
| #31199 — CA03 - O usuário deve ser informado no modal se há inscritos no evento | — | Sprint 1 | Especificado abaixo |
| #31239 — CA04 - Organização deve conseguir excluir evento a partir da listagem | — | Sprint 1 | Especificado abaixo |
| #31240 — CA05 - Organização deve conseguir excluir evento a partir da consulta específica | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31241-CA31198 — Confirmar exclusão de evento em modal

**Objetivo:** Confirmar exclusão de evento em modal.

**Origem:** CA #31198. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão sem inscrições. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar excluir e cancelar o modal de confirmação. | O modal é apresentado e o evento permanece. |
| 2 | Repetir a solicitação e confirmar. | O evento é excluído somente após confirmar. |

**Observação:** O CA exige modal; a implementação de uma página de confirmação, isoladamente, não comprova esse requisito.

### SPEC-S1-US31241-CA31199 — Informar presença de inscritos na confirmação de exclusão

**Objetivo:** Informar presença de inscritos na confirmação de exclusão.

**Origem:** CA #31199. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; preparar Mutirão para cada variação. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar exclusão de Mutirão. | A confirmação de exclusão é apresentada. |
| 2 | Conferir o aviso sobre inscrições e cancelar. | O aviso corresponde ao estado da variação; o evento permanece após cancelar. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento com 0 inscritos | Informar ausência de inscritos |
| V02 | Evento com 1 inscrito | Informar presença de inscrito antes da confirmação |

### TC-S1-US31241-CA31239 — Excluir evento a partir de Meus eventos

**Objetivo:** Excluir evento a partir de Meus eventos.

**Origem:** CA #31239. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão sem inscrições. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Na listagem Meus eventos, solicitar exclusão de Mutirão e confirmar. | A exclusão é concluída. |
| 2 | Reabrir a listagem e consultar a persistência. | Mutirão foi removido e não aparece na listagem. |

### TC-S1-US31241-CA31240 — Excluir evento a partir dos detalhes

**Objetivo:** Excluir evento a partir dos detalhes.

**Origem:** CA #31240. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão sem inscrições. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Nos detalhes de Mutirão, solicitar exclusão e confirmar. | A exclusão é concluída. |
| 2 | Reconsultar o evento. | O evento não está mais cadastrado. |
