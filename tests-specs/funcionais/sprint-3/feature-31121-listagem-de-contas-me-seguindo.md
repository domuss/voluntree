# Sprint 3 — Feature #31121: Listagem de contas (me) seguindo

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#clara-almeida)

**Classificação:** especificação funcional de aceitação. **Responsável:** Clara Almeida. **Fonte:** export do OpenProject de 30/11/2026, pp. 1–8.

## US #31122 — Listagem básica de contas seguindo

**Estado no OpenProject:** `New`. **Tarefas:** #34621–#34623.

### TC-S3-US31122-CA34649 — Consultar a lista básica de seguidores

**Objetivo:** Consultar a lista básica de seguidores.

**Origem:** CA #34649. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** A listagem de seguidores ainda está sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a lista de seguidores de A e o perfil de D. Repetir com lista vazia. | Só quem segue A é exibido. Os perfis são acessíveis e o vazio é informado. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

## US #31123 — Listagem de contas seguindo com busca e ordenação

**Estado no OpenProject:** `New`. **Tarefas:** #34586–#34588.

### SPEC-S3-US31123-CA34650 — Buscar por nome somente nos seguidores

**Objetivo:** Buscar por nome somente nos seguidores.

**Origem:** CA #34650. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** A listagem de seguidores ainda está sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Buscar o nome da variação na lista de seguidores da sessão e limpar o filtro quando indicado. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Buscar parte do nome de um seguidor | Encontrar correspondências somente entre seguidores. |
| V02 | Buscar conta fora da lista e depois limpar | Exibir busca vazia e recuperar os seguidores da sessão ao limpar. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-US31123-CA34651 — Combinar busca e ordenação de seguidores

**Objetivo:** Combinar busca e ordenação de seguidores.

**Origem:** CA #34651. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** A listagem de seguidores ainda está sem rota na baseline.

**Pré-condições e dados:** A segue B e C. D segue A, e E está fora de ambas as listas. Usar nomes semelhantes, acentuados e repetidos para as consultas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Aplicar a busca e a ordenação da variação na lista de seguidores e conferir os nomes retornados. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Ordenar resultado filtrado com nomes iguais | Manter a busca e um desempate estável. |
| V02 | Campo de ordenação inválido | Tratar parâmetro inválido e preservar a consulta da sessão. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.
