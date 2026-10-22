# Sprint 1 — Feature #30581: Exclusão de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31241 — Exclusão desprotegida de evento

**Fonte:** Version `Sprint 1`; status `Closed`.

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

**Origem:** CA #31198. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:delete_event`; métodos `GET/POST(_method=DELETE)`.

**Pré-condições e dados:** ONG Casa Amiga autenticada; Mutirão sem inscrições; detalhes ou Meus eventos abertos. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Excluir e observar a navegação e a persistência. | Um modal identificado como diálogo abre sobre a página atual; nenhum evento é removido. |
| 2 | Cancelar o modal. | O modal fecha; página e evento permanecem. |
| 3 | Abrir novamente e confirmar a exclusão. | O evento sem inscritos é removido e o fluxo retorna à listagem de eventos. |

**Regra/limite:** D05: modal obrigatório. A página própria atual é uma divergência a evidenciar; o POST de exclusão deve conservar autorização e CSRF.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_exclusao).

### SPEC-S1-US31241-CA31199 — Informar presença de inscritos na confirmação de exclusão

**Objetivo:** Informar presença de inscritos na confirmação de exclusão.

**Origem:** CA #31199. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:delete_event`; métodos `GET/POST(_method=DELETE)`.

**Pré-condições e dados:** ONG organizadora autenticada; preparar Mutirão para cada variação. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar exclusão pelo modal. | O modal apresenta a quantidade de inscritos do evento antes de qualquer operação. |
| 2 | Conferir a ação disponível e cancelar. | Com inscritos, a exclusão permanece bloqueada; sem inscritos, pode ser confirmada. Cancelar não altera registros. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento sem inscritos | Informar 0; permitir confirmação |
| V02 | Evento com Clara inscrita | Informar 1; impedir exclusão |

**Regra/limite:** D08: não existe checkbox que autorize apagar inscrições. Evento com inscrição é preservado pelo servidor, inclusive em chamada direta.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_exclusao).

### TC-S1-US31241-CA31239 — Excluir evento a partir de Meus eventos

**Objetivo:** Excluir evento a partir de Meus eventos.

**Origem:** CA #31239. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:delete_event`; métodos `GET/POST(_method=DELETE)`.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão sem inscrições. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Na listagem Meus eventos, solicitar exclusão de Mutirão e confirmar. | A exclusão é concluída. |
| 2 | Reabrir a listagem e consultar a persistência. | Mutirão foi removido e não aparece na listagem. |

**Regra/limite:** D05/D08: confirmação em modal e exclusão permitida somente sem inscrições; após excluir, a home pode redirecionar para a listagem.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_exclusao).

### TC-S1-US31241-CA31240 — Excluir evento a partir dos detalhes

**Objetivo:** Excluir evento a partir dos detalhes.

**Origem:** CA #31240. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:delete_event`; métodos `GET/POST(_method=DELETE)`.

**Pré-condições e dados:** ONG organizadora autenticada; Mutirão sem inscrições. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Nos detalhes de Mutirão, solicitar exclusão e confirmar. | A exclusão é concluída. |
| 2 | Reconsultar o evento. | O evento não está mais cadastrado. |

**Regra/limite:** D05/D08: confirmação em modal e exclusão permitida somente sem inscrições; após excluir, a home pode redirecionar para a listagem.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_exclusao).

## Complementos da revisão de 21/10/2026

### TC-S1-US31241-bloqueio-inscritos — Bloquear exclusão de evento com inscrições

**Objetivo:** Bloquear exclusão de evento com inscrições.

**Origem:** Decisão/US/tarefa #31241. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:delete_event`; métodos `GET/POST(_method=DELETE)`.

**Pré-condições e dados:** Casa Amiga autenticada; Mutirão possui inscrição de Clara. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o modal de exclusão. | O aviso informa 1 inscrito e não permite confirmar a remoção. |
| 2 | Tentar a exclusão diretamente pelo endpoint, com sessão e CSRF válidos. | HTTP 409 com informação de impedimento; evento e inscrição permanecem intactos. |

**Regra/limite:** D08: proteção obrigatória no servidor; bloqueio apenas no navegador não atende ao contrato.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_exclusao).
