# Sprint 2 — Feature #30581: Exclusão de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #32227 — Exclusão protegida de evento

**Fonte:** Version `Sprint 2`; status `Closed`.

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

**Origem:** CA #31197. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:delete_event`; métodos `GET/POST(_method=DELETE)`.

**Pré-condições e dados:** Mutirão pertence a Casa Amiga; duas organizações autenticadas em sessões separadas; recriar evento antes de cada variação. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar e confirmar exclusão como a organização da variação, inclusive por URL direta. | A autorização corresponde ao resultado da variação. |
| 2 | Consultar a persistência do evento. | O evento só foi removido pela própria organizadora. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Casa Amiga, organizadora | Excluir após confirmação |
| V02 | ONG Vizinha, não organizadora | Recusar e informar recurso não encontrado; manter evento |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_exclusao).
