# Sprint 2 — Feature #30998: Listagem de inscrições

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31129 — Listagem completa de inscrições

**Fonte:** Version `Sprint 2`; status `Specified`; prioridade `Normal`.

**Descrição da US:** DADO que o usuário esteja autenticado e possua inscrições em eventos QUANDO acessar a página de suas inscrições ENTÃO o sistema deve apresentar a listagem dos eventos nos quais o usuário está inscrito.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31545 | [back] Criar rota de listagem de inscrições — Criar View e configuracao de rota em urls.py, view deve ter paginacao, filtros basicos. | Sprint 2 |
| #31547 | [back] Criar consulta de inscrições do usuário (subtarefa de #31545) | Sprint 2 |
| #31549 | [front] Criar tela de listagem de inscrições | Sprint 2 |
| #31550 | [front] Criar componente de inscrição (subtarefa de #31549) | Sprint 2 |
| #31552 | [front] Criar estado de listagem vazia (subtarefa de #31549) | Sprint 2 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S2-US31129-listagem — Listar inscrições do usuário autenticado

**Objetivo:** Listar inscrições do usuário autenticado.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e inscrita em Mutirão e Campanha; João inscrito somente em Visita. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Minhas inscrições. | A página de inscrições é apresentada. |
| 2 | Conferir os eventos listados. | Mutirão e Campanha aparecem; a inscrição de João em Visita não aparece. |

### TC-S2-US31129-lista-vazia — Informar ausência de inscrições

**Objetivo:** Informar ausência de inscrições.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e sem inscrições em eventos. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Minhas inscrições. | A página é apresentada sem erro. |
| 2 | Conferir a área de listagem. | É exibida uma mensagem informativa de ausência de inscrições. |

**Observação:** Derivado da subtarefa 31552, vinculada à tarefa 31549; não há CA formal para esta US.
