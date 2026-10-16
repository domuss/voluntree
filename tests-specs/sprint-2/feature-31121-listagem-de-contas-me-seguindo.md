# Sprint 2 — Feature #31121: Listagem de contas (me) seguindo

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31122 — Listagem básica de contas seguindo

**Fonte:** Version `Sprint 2`; status `New`; prioridade `Normal`.

**Descrição da US:** **DADO** que o usuário esteja autenticado **QUANDO** acessar a opção de visualizar seus seguidores **ENTÃO** o sistema deverá exibir a listagem básica das contas que seguem aquele usuário.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S2-US31122-seguidores — Consultar seguidores

**Objetivo:** Consultar seguidores.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; João segue Clara; Casa Amiga não segue Clara. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a lista de seguidores de Clara. | A lista é apresentada. |
| 2 | Conferir as contas listadas. | João aparece; Casa Amiga não aparece. |

**Observação:** Derivado apenas da descrição da US; não há CAs nem tarefas detalhadas exportados.
