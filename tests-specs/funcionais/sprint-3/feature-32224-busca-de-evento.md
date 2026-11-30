# Sprint 3 — Feature #32224: Busca de evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#arthur-araújo)

**Classificação:** especificação funcional de aceitação. **Responsável:** Arthur Araújo. **Fonte:** export do OpenProject de 30/11/2026, pp. 4–5, 8–11 e 14.

A busca por título e descrição está na [especificação da Sprint 2](../sprint-2/feature-32224-busca-de-evento.md).

A atribuição de Arthur consta nas tarefas do pacote.

## US #34655 — Busca aprimorada de evento

**Estado no OpenProject:** `Closed`; melhoria #33370 e CA #32674 em `Confirmed`. **Tarefas:** #34656–#34658.

### SPEC-S3-US34655-CA32674 — Buscar no título e na descrição sem distinguir caixa ou acentos

**Objetivo:** Buscar no título e na descrição sem distinguir caixa ou acentos.

**Origem:** CA #32674. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:list_events` (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar o termo da variação no parâmetro `q` da listagem de eventos e conferir os resultados. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Título Mutirão e busca MUTIRAO | Encontrar o evento pelo título, sem distinguir caixa ou acento. |
| V02 | Descrição com Doação e busca DOACAO | Encontrar o evento pela descrição, sem distinguir caixa ou acento. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
