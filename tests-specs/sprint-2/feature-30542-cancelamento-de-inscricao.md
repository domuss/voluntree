# Sprint 2 — Feature #30542: Cancelamento de  inscrição

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31128 — Cancelamento de  inscrição

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Low`.

**Descrição da US:** DADO que o usuário esteja autenticado e esteja inscrito em um evento QUANDO acessar sua listagem de inscrições e clicar no botão de cancelamento da inscrição ENTÃO o sistema deve solicitar confirmação e, após confirmar, deve cancelar a inscrição do usuário no evento.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31576 | [front] Criar botão de cancelamento de inscrição | Sprint 2 |
| #31578 | [back] Criar rota de cancelamento de inscrição | Sprint 2 |
| #31580 | [back] Implementar exclusão da inscrição | Sprint 2 |
| #31581 | [back] Criar validação do usuário inscrito (subtarefa de #31580) | Sprint 2 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S2-US31128-cancelamento — Cancelar a própria inscrição após confirmar

**Objetivo:** Cancelar a própria inscrição após confirmar.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e inscrita em Mutirão; João também inscrito. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Em Minhas inscrições, solicitar cancelamento e cancelar a confirmação. | A confirmação é solicitada e a inscrição permanece. |
| 2 | Solicitar novamente e confirmar. | Somente a inscrição de Clara é removida; a de João permanece. |
