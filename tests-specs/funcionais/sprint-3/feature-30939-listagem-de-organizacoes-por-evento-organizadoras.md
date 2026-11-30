# Sprint 3 — Feature #30939: Listagem de organizações por evento (organizadoras)

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#clara-almeida)

**Classificação:** especificação funcional de aceitação. **Responsável:** Clara Almeida. **Fonte:** export do OpenProject de 30/11/2026, pp. 1–8.

## US #31099 — Listagem de organizadores por evento com paginação e ordenação

**Estado no OpenProject:** `New`. **Tarefas:** #34592, #34593, #34602.

### SPEC-S3-US31099-CA34634 — Paginar somente as organizações vinculadas ao evento

**Objetivo:** Paginar somente as organizações vinculadas ao evento.

**Origem:** CA #34634. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `event:event_details` (GET) apresenta a lista básica. A consulta paginada ainda está pendente na baseline.

**Pré-condições e dados:** dois eventos com participantes e responsáveis distintos. No evento de teste, cadastrar pessoas/ONGs em quantidade que ocupe pelo menos duas páginas, com nomes em ordem de inserção diferente da alfabética e nomes repetidos. Usar também um evento sem vínculos e uma conta sem acesso.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a consulta de organizações do evento e comparar os vínculos retornados pela variação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento com 22 organizações adicionais e `?page=2` | Retornar apenas os itens correspondentes à segunda página. |
| V02 | Organização vinculada somente ao outro evento | Exibir somente as organizações do evento consultado. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US31099-CA34635 — Manter a ordem por nome entre páginas

**Objetivo:** Manter a ordem por nome entre páginas.

**Origem:** CA #34635. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `event:event_details` (GET) apresenta a lista básica. A consulta paginada ainda está pendente na baseline.

**Pré-condições e dados:** dois eventos com participantes e responsáveis distintos. No evento de teste, cadastrar pessoas/ONGs em quantidade que ocupe pelo menos duas páginas, com nomes em ordem de inserção diferente da alfabética e nomes repetidos. Usar também um evento sem vínculos e uma conta sem acesso.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar as organizações em ordem de nome e conferir o desempate ao navegar entre páginas. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Organizações vinculadas com nomes distintos | Ordenar por nome na consulta básica. |
| V02 | Nomes iguais cruzando páginas | Manter ordem entre páginas e um desempate sem duplicatas. |

**Automação:** Teste de componente, Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.

### SPEC-S3-US31099-CA34636 — Verificar acesso e estados da lista de organizações

**Objetivo:** Verificar acesso e estados da lista de organizações.

**Origem:** CA #34636. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#clara-almeida).

**Contrato HTTP:** `event:event_details` (GET) apresenta a lista básica. A consulta paginada ainda está pendente na baseline.

**Pré-condições e dados:** dois eventos com participantes e responsáveis distintos. No evento de teste, cadastrar pessoas/ONGs em quantidade que ocupe pelo menos duas páginas, com nomes em ordem de inserção diferente da alfabética e nomes repetidos. Usar também um evento sem vínculos e uma conta sem acesso.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar as organizações usando o perfil, evento ou parâmetro da variação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento sem organizadores na consulta básica | Exibir mensagem de lista vazia. |
| V02 | Perfis autorizados e não autorizados na listagem paginada | Aplicar a autorização da listagem e apresentar somente vínculos do evento. |
| V03 | Parâmetro de página inválido na listagem de organizações | Tratar o parâmetro sem misturar vínculos. |

**Automação:** Funcional HTTP. **Prontidão:** Aguardando a implementação das variações bloqueadas.
