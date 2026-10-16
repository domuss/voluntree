# Sprint 2 — Feature #30984: Exclusão de conta seguida

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31117 — Exclusão de conta seguida no perfil seguido

**Fonte:** Version `Sprint 2`; status `New`; prioridade `Normal`.

**Descrição da US:** **DADO** que o usuário esteja autenticado e siga determinada conta **QUANDO** selecionar a opção **Deixar de seguir** **ENTÃO** a relação de seguimento deverá ser removida

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S2-US31117-deixar-seguir — Deixar de seguir outra conta

**Objetivo:** Deixar de seguir outra conta.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e seguindo Casa Amiga. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Deixar de seguir no perfil de Casa Amiga. | A operação é concluída. |
| 2 | Recarregar e consultar a relação. | A relação de seguimento foi removida. |

**Observação:** Derivado apenas da descrição da US; não há CAs nem tarefas detalhadas exportados.
