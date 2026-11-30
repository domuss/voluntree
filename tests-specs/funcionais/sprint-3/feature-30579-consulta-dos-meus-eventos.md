# Sprint 3 — Feature #30579: Consulta dos meus eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#arthur-araújo)

**Classificação:** especificação funcional de aceitação. **Responsável:** Arthur Araújo. **Fonte:** export do OpenProject de 30/11/2026, pp. 4–5, 8–11 e 14.

A atribuição de Arthur consta nas tarefas do pacote.

## US #34669 — Cancelamento de evento preservando os registros

**Estado no OpenProject:** `Closed`; CAs #34682–#34684 em `New`. **Tarefas:** #34685–#34688.

### SPEC-S3-US34669-CA34682 — Confirmar cancelamento lógico preservando os registros

**Objetivo:** Confirmar cancelamento lógico preservando os registros.

**Origem:** CA #34682. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:cancel_event` (GET/POST), detalhes, eventos próprios e inscrições (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a confirmação, executar a decisão da variação e reconsultar o estado e os vínculos do evento. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Abrir a confirmação sem enviar | Preservar estado e registros do evento. |
| V02 | Desistir pela interface | Voltar sem cancelar o evento. |
| V03 | Confirmar o cancelamento | Marcar cancelado e preservar inscrições, credenciamentos e vínculos. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para execução.

### SPEC-S3-US34669-CA34683 — Recusar inscrição e credenciamento no evento cancelado

**Objetivo:** Recusar inscrição e credenciamento no evento cancelado.

**Origem:** CA #34683. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:cancel_event` (GET/POST), detalhes, eventos próprios e inscrições (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Com o evento cancelado, enviar a ação da variação diretamente e verificar se uma inscrição ou presença foi registrada. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Tentar nova inscrição em evento cancelado | Recusar sem criar inscrição. |
| V02 | Tentar credenciar por URL direta | Recusar sem registrar presença. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34669-CA34684 — Exibir cancelamento e restringir a ação às responsáveis

**Objetivo:** Exibir cancelamento e restringir a ação às responsáveis.

**Origem:** CA #34684. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:cancel_event` (GET/POST), detalhes, eventos próprios e inscrições (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar a situação na interface ou enviar o cancelamento com o perfil da variação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Consultar evento cancelado em detalhes, Meus eventos e Minhas inscrições | Exibir a indicação de cancelamento. |
| V02 | Outra ONG tenta cancelar por URL direta | Recusar sem alterar o evento. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
