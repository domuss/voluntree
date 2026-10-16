# Sprint 2 — Feature #30988: Listagem de contas seguidas

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31119 — Listagem básica de contas seguidas

**Fonte:** Version `Sprint 2`; status `New`; prioridade `Normal`.

**Descrição da US:** **DADO** que o usuário esteja autenticado **QUANDO** acessar a opção **Contas seguidas** **ENTÃO** o sistema deverá exibir a listagem básica das contas que aquele usuário segue.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S2-US31119-seguidas — Consultar contas seguidas

**Objetivo:** Consultar contas seguidas.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada seguindo Casa Amiga; João não é seguido por Clara. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Contas seguidas. | A lista é apresentada. |
| 2 | Conferir as contas listadas. | Casa Amiga aparece; João não aparece. |

**Observação:** Derivado apenas da descrição da US; não há CAs nem tarefas detalhadas exportados.
