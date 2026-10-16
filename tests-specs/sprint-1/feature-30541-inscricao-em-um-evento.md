# Sprint 1 — Feature #30541: Inscrição em um evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31127 — Inscrição simples em um evento

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `High`.

**Descrição da US:** DADO que o usuário esteja autenticado e o evento esteja disponível para inscrição QUANDO acessar os detalhes do evento e clicar no botão de inscrição ENTÃO o sistema deve solicitar a confirmação da inscrição e, após confirmar, deve registrar a inscrição do usuário no evento.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #31504 | [front] Criar botão de inscrição/desisnscrição do evento | Sprint 1 |
| #31507 | [front] Criar mensagens de feedback sobre a inscricao | Sprint 1 |
| #31508 | [front] Criar indicação de usuário já inscrito no evento | Sprint 1 |
| #31509 | [back] Criar rota de inscrição em evento | Sprint 1 |
| #31515 | [back] Criar validação de inscrição duplicada | Sprint 1 |
| #32394 | [back] Criar view de desinscrição de evento | Sprint 1 |
| #32395 | [back] Criar rota de desinscrição de evento | Sprint 1 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S1-US31127-inscricao — Inscrever voluntário em evento disponível

**Objetivo:** Inscrever voluntário em evento disponível.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara voluntária autenticada; Mutirão futuro com vaga disponível e sem inscrição de Clara. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir os detalhes e solicitar inscrição. | A confirmação da inscrição é solicitada. |
| 2 | Confirmar e recarregar os detalhes. | Existe uma inscrição de Clara; a interface informa que ela está inscrita. |

### TC-S1-US31127-duplicidade — Impedir inscrição duplicada

**Objetivo:** Impedir inscrição duplicada.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e já inscrita em Mutirão. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Reenviar a solicitação de inscrição. | A operação informa que a voluntária já está inscrita. |
| 2 | Consultar as inscrições do evento. | Há exatamente uma inscrição de Clara. |

**Observação:** Derivado da tarefa 31515; não há CA formal exportado para esta US.
