# Sprint 1 — Feature #32144: Configuração do uv

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32151 — Configuração do uv

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32152 | Gerar pyproject.toml com uv | Sprint 1 |
| #32153 | Gerar .python-version com uv | Sprint 1 |
| #32154 | Gerar uv.lock com uv | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32146 — CA01 - O projeto deve ter pyproject.toml | — | Sprint 1 | Especificado abaixo |
| #32149 — CA02 - O projeto deve ter .python-version | — | Sprint 1 | Especificado abaixo |
| #32150 — CA03 - O projeto deve ter uv.lock | — | Sprint 1 | Especificado abaixo |


### TC-S1-US32151-CA32146 — Verificar arquivo pyproject.toml

**Objetivo:** Verificar arquivo pyproject.toml.

**Origem:** CA #32146. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Checkout da baseline disponível na raiz do projeto. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar a raiz do repositório e localizar pyproject.toml. | O arquivo existe na baseline. |
| 2 | Abrir o arquivo para leitura. | O arquivo pode ser lido e está versionado no projeto. |

### TC-S1-US32151-CA32149 — Verificar arquivo .python-version

**Objetivo:** Verificar arquivo .python-version.

**Origem:** CA #32149. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Checkout da baseline disponível na raiz do projeto. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar a raiz do repositório e localizar .python-version. | O arquivo existe na baseline. |
| 2 | Abrir o arquivo para leitura. | O arquivo pode ser lido e está versionado no projeto. |

### TC-S1-US32151-CA32150 — Verificar arquivo uv.lock

**Objetivo:** Verificar arquivo uv.lock.

**Origem:** CA #32150. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Checkout da baseline disponível na raiz do projeto. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar a raiz do repositório e localizar uv.lock. | O arquivo existe na baseline. |
| 2 | Abrir o arquivo para leitura. | O arquivo pode ser lido e está versionado no projeto. |
