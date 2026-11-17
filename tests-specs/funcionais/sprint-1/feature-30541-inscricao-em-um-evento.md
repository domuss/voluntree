# Sprint 1 — Feature #30541: Inscrição em um evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31127 — Inscrição simples em um evento

**Fonte:** Version `Sprint 1`; status `Closed`.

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

**Origem:** US/tarefa (sem CA formal). **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `volunteer:subscribe`; métodos `POST`.

**Pré-condições e dados:** Clara voluntária autenticada; Mutirão futuro com vaga disponível e sem inscrição de Clara. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir os detalhes e solicitar inscrição. | A confirmação da inscrição é solicitada. |
| 2 | Confirmar e recarregar os detalhes. | Existe uma inscrição de Clara; a interface informa que ela está inscrita. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#inscricoes).

### TC-S1-US31127-duplicidade — Impedir inscrição duplicada

**Objetivo:** Impedir inscrição duplicada.

**Origem:** US/tarefa (sem CA formal). **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `volunteer:subscribe`; métodos `POST`.

**Pré-condições e dados:** Clara autenticada e já inscrita em Mutirão. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Reenviar a solicitação de inscrição. | A operação informa que a voluntária já está inscrita. |
| 2 | Consultar as inscrições do evento. | Há exatamente uma inscrição de Clara. |

**Regra/limite:** Derivado da tarefa 31515; não há CA formal exportado para esta US.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#inscricoes).

## Complementos da revisão de 21/10/2026

### SPEC-S1-US31127-evento-indisponivel — Recusar inscrição em evento indisponível

**Objetivo:** Recusar inscrição em evento indisponível.

**Origem:** Decisão/US/tarefa #31127. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `volunteer:subscribe`; métodos `POST`.

**Pré-condições e dados:** Clara autenticada e sem inscrição; evento conforme variação. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar POST de inscrição diretamente, sem depender de botão habilitado. | Servidor recusa o estado indisponível sem erro interno. |
| 2 | Consultar inscrições e disponibilidade. | Nenhuma inscrição de Clara é criada; contagens permanecem consistentes. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento encerrado | 409; sem inscrição |
| V02 | Evento aberto, sem vagas | 302 com feedback de falta de vagas; sem inscrição |

**Regra/limite:** D10 e regras de disponibilidade; a capacidade deve ser revalidada no servidor.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#inscricoes).
