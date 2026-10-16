# Sprint 2 — Feature #30581: Exclusão de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32227 — Exclusão protegida de evento

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Immediate`.

**Descrição da US:** DADO que uma organização está na listagem ou consulta de evento específico QUANDO tentar de alguma forma excluir um evento do qual não participa como organizador ENTÃO o sistema impedir e mostrar uma mensagem de recurso não encontrado

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32670 | [front] Remover botão de exclusão de qualquer organização | Sprint 2 |
| #32671 | [back] Criar validação de autorização de exclusão | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31197 — CA01 - Apenas organizadores do evento podem excluí-lo | — | Sprint 2 | Especificado abaixo |


### SPEC-S2-US32227-CA31197 — Restringir exclusão aos organizadores do evento

**Objetivo:** Restringir exclusão aos organizadores do evento.

**Origem:** CA #31197. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Mutirão pertence a Casa Amiga; duas organizações autenticadas em sessões separadas; recriar evento antes de cada variação. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar e confirmar exclusão como a organização da variação, inclusive por URL direta. | A autorização corresponde ao resultado da variação. |
| 2 | Consultar a persistência do evento. | O evento só foi removido pela própria organizadora. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Casa Amiga, organizadora | Excluir após confirmação |
| V02 | ONG Vizinha, não organizadora | Recusar e informar recurso não encontrado; manter evento |
