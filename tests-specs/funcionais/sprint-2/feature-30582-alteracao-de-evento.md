# Sprint 2 — Feature #30582: Alteração de evento

[Plano](README.md) · [Decisões](../README.md#regras-aprovadas)

Confirmação de bugs da sprint 2 relacionados analiticamente à alteração de eventos. A US #31135 permanece na Sprint 1; não houve realocação da US.
## Complementos da revisão de 21/10/2026

### SPEC-S2-BUG33362-edicao-alheia — Recusar edição de evento de outra organização

**Objetivo:** Recusar edição de evento de outra organização.

**Origem:** Bug #33362. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `event:edit_event`; métodos `GET/POST`.

**Pré-condições e dados:** Casa Amiga autenticada; evento Campanha pertence somente à ONG Vizinha; guardar todos os dados e vínculos antes da tentativa. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a requisição da variação à edição de Campanha. | HTTP 404; nenhum formulário editável nem alteração é disponibilizado. |
| 2 | Reconsultar evento e associações. | Título, descrição, data e organizadoras permanecem exatamente iguais ao estado inicial. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | GET formulário de edição | 404; sem mutação |
| V02 | POST com dados válidos alterados | 404; sem mutação |

**Regra/limite:** Confirmação do bug Closed; vínculo analítico à feature de alteração. Testar por URL direta, sem depender de botão oculto.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_gestao).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.

### SPEC-S2-BUG33364-acoes-por-organizador — Mostrar ações apenas às organizações do evento

**Objetivo:** Mostrar ações apenas às organizações do evento.

**Origem:** Bug #33364. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `event:edit_event`; métodos `GET/POST`.

**Pré-condições e dados:** Dois eventos, um de Casa Amiga e outro só de Vizinha; sessões de organizadora e não organizadora. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a página e o perfil da variação. | Ações de editar/excluir respeitam o vínculo ao evento. |
| 2 | Conferir a presença e a ausência das ações para o evento em questão. | Só a própria organizadora recebe ações de gestão; voluntários e outra ONG não recebem. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Detalhes como organizadora | Editar/excluir presentes |
| V02 | Detalhes como outra ONG | Editar/excluir ausentes |
| V03 | Detalhes como voluntário | Editar/excluir ausentes |
| V04 | Meus eventos como organizadora | Só eventos próprios e suas ações |

**Regra/limite:** Confirmação do bug Closed. A ocultação de link não substitui o teste de autorização do bug #33362.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#eventos_gestao).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.
