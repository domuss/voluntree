# Sprint 3 — Feature #30984: Exclusão de conta seguida

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#clara-almeida)

**Classificação:** especificação funcional de aceitação. **Responsável:** Clara Almeida. **Fonte:** export do OpenProject de 30/11/2026, pp. 1–8.

## US #31117 — Exclusão de conta seguida no perfil seguido

**Estado no OpenProject:** `New`; CA compartilhado #34645. **Tarefas:** #34609–#34611.

### SPEC-S3-US31117-CA34642 — Remover seguimento de forma persistente e idempotente

**Objetivo:** Remover seguimento de forma persistente e idempotente.

**Origem:** CA #34642. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** As ações de remoção ainda estão sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar a remoção de A → B conforme a variação e consultar o seguimento após recarregar. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Primeira remoção do seguimento | Remover somente o vínculo da sessão e persistir após recarregar. |
| V02 | Repetir a solicitação de remoção | Manter o vínculo ausente sem alterar terceiros. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### TC-S3-US31117-CA34643 — Deixar de seguir a partir do perfil

**Objetivo:** Deixar de seguir a partir do perfil.

**Origem:** CA #34643. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** As ações de remoção ainda estão sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o perfil seguido; na variação de navegador, acionar Deixar de seguir e conferir vínculo e totais. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Consultar perfil de uma conta seguida | Oferecer a ação Deixar de seguir no perfil. |
| V02 | Acionar Deixar de seguir e verificar totais | Remover vínculo e atualizar estado e totais. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Aguardando a implementação das variações bloqueadas.

## US #31118 — Exclusão de conta seguida na listagem de contas seguidas no perfil

**Estado no OpenProject:** `New`; CA compartilhado #34642. **Tarefas:** #34612–#34614.

### TC-S3-US31118-CA34644 — Deixar de seguir pela lista própria

**Objetivo:** Deixar de seguir pela lista própria.

**Origem:** CA #34644. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** As ações de remoção ainda estão sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a lista de contas seguidas de A e remover B e depois C. | Os itens somem após sucesso e a lista informa quando fica vazia. |

**Automação:** Funcional navegador. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-US31118-CA34645 — Preservar vínculo após falha ou tentativa indevida

**Objetivo:** Preservar vínculo após falha ou tentativa indevida.

**Origem:** CA #34645. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** As ações de remoção ainda estão sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Provocar a falha ou usar o perfil da variação ao tentar remover a conta seguida. Conferir o vínculo e a lista. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Falha simulada na remoção pela interface | Informar a falha e manter o item na listagem. |
| V02 | Outra sessão ou visitante tenta remover vínculo | Recusar e preservar o vínculo original. |

**Automação:** Funcional navegador, Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.
