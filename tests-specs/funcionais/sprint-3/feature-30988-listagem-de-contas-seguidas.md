# Sprint 3 — Feature #30988: Listagem de contas seguidas

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#clara-almeida)

**Classificação:** especificação funcional de aceitação. **Responsável:** Clara Almeida. **Fonte:** export do OpenProject de 30/11/2026, pp. 1–8.

## US #31119 — Listagem básica de contas seguidas

**Estado no OpenProject:** `New`. **Tarefas:** #34615–#34617.

### TC-S3-US31119-CA34646 — Consultar a lista básica de contas seguidas

**Objetivo:** Consultar a lista básica de contas seguidas.

**Origem:** CA #34646. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** A listagem de contas seguidas ainda está sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Da sessão de A, abrir contas seguidas e o perfil de B. Repetir com lista vazia. | Só B e C estão na lista de A. Os perfis são acessíveis e o vazio é informado. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

## US #31120 — Listagem de contas seguidas com busca e ordenação

**Estado no OpenProject:** `New`. **Tarefas:** #34618–#34620.

### SPEC-S3-US31120-CA34647 — Buscar por nome somente nas contas seguidas

**Objetivo:** Buscar por nome somente nas contas seguidas.

**Origem:** CA #34647. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** A listagem de contas seguidas ainda está sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Buscar o nome da variação na lista própria e limpar a busca quando indicado. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Buscar parte do nome de uma conta seguida | Retornar correspondências apenas dentro das contas seguidas. |
| V02 | Buscar conta fora da lista e depois limpar | Exibir busca vazia e restaurar apenas as próprias contas ao limpar. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-US31120-CA34648 — Combinar busca e ordenação de contas seguidas

**Objetivo:** Combinar busca e ordenação de contas seguidas.

**Origem:** CA #34648. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** A listagem de contas seguidas ainda está sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Aplicar a busca e o parâmetro de ordenação da variação e comparar os itens e a ordem. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Ordenar resultado filtrado com nomes iguais | Manter filtro e um desempate estável. |
| V02 | Campo de ordenação inválido | Tratar o parâmetro e preservar a consulta da sessão. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.
