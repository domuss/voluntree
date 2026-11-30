# Sprint 3 — Feature #30938: Listagem de voluntários por evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#clara-almeida)

**Classificação:** especificação funcional de aceitação. **Responsável:** Clara Almeida. **Fonte:** export do OpenProject de 30/11/2026, pp. 1–8.

## US #31095 — Listagem de voluntários por evento com paginação e ordenação

**Estado no OpenProject:** `New`; atribuição da US em branco, com tarefas de Clara. **Tarefas:** #34589–#34591.

### SPEC-S3-US31095-CA34631 — Paginar os inscritos de um evento

**Objetivo:** Paginar os inscritos de um evento.

**Origem:** CA #34631. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `event:event_volunteers` (GET).

**Pré-condições e dados:** dois eventos com participantes e responsáveis distintos. No evento de teste, cadastrar pessoas/ONGs em quantidade que ocupe pelo menos duas páginas, com nomes em ordem de inserção diferente da alfabética e nomes repetidos. Usar também um evento sem vínculos e uma conta sem acesso.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a consulta de voluntários do evento e comparar os inscritos devolvidos nas páginas solicitadas. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento com 22 inscritos; primeira e segunda página | Apresentar páginas distintas cobrindo os inscritos do mesmo evento uma vez cada. |
| V02 | Evento com inscritos e outro evento como controle | Consultar apenas os inscritos do evento escolhido. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US31095-CA34632 — Preservar a ordem por nome entre páginas

**Objetivo:** Preservar a ordem por nome entre páginas.

**Origem:** CA #34632. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `event:event_volunteers` (GET).

**Pré-condições e dados:** dois eventos com participantes e responsáveis distintos. No evento de teste, cadastrar pessoas/ONGs em quantidade que ocupe pelo menos duas páginas, com nomes em ordem de inserção diferente da alfabética e nomes repetidos. Usar também um evento sem vínculos e uma conta sem acesso.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar os inscritos em ordem de nome. Quando houver paginação, seguir o link da próxima página e verificar os empates. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Nomes distintos inseridos fora da ordem alfabética | Ordenar a lista básica por nome. |
| V02 | Mais de uma página, com nomes iguais | Preservar a ordenação entre páginas sem duplicar ou omitir empatados. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-US31095-CA34633 — Verificar acesso e estados da listagem de voluntários

**Objetivo:** Verificar acesso e estados da listagem de voluntários.

**Origem:** CA #34633. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `event:event_volunteers` (GET).

**Pré-condições e dados:** dois eventos com participantes e responsáveis distintos. No evento de teste, cadastrar pessoas/ONGs em quantidade que ocupe pelo menos duas páginas, com nomes em ordem de inserção diferente da alfabética e nomes repetidos. Usar também um evento sem vínculos e uma conta sem acesso.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar a listagem de voluntários diretamente com a sessão ou parâmetro da variação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | ONG responsável pelo evento | Listar somente voluntários inscritos nesse evento. |
| V02 | Outra ONG sem vínculo | Recusar acesso por URL direta. |
| V03 | Evento sem inscritos | Exibir mensagem informativa na lista. |
| V04 | Visitante sem sessão | Exigir autenticação e preservar a rota solicitada. |
| V05 | Parâmetro de página inválido | Tratar o parâmetro sem exibir inscrições de outro evento. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.
