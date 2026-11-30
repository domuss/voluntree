# Sprint 3 — Feature #31144: Criação de projeto Django

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#arthur-araújo)

**Classificação:** especificação de validação do ambiente implantado. **Responsável:** Arthur Araújo. **Fonte:** export do OpenProject de 30/11/2026, pp. 4–5, 8–11 e 14.

A atribuição de Arthur consta nas tarefas do pacote.

## US #36984 — Disponibilizar o Voluntree no Render para validação da equipe

**Estado no OpenProject:** `Closed`. **Tarefas:** #36985–#36987.

### SPEC-S3-US36984-render — Validar migrações, estáticos e acesso no ambiente Render

**Objetivo:** Validar migrações, estáticos e acesso no ambiente Render.

**Origem:** US #36984 e tarefas do pacote. **Classificação:** especificação de validação do ambiente implantado. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** Acesso HTTP ao serviço implantado após build e início do processo web.

**Pré-condições e dados:** Ambiente de validação com PostgreSQL e dados de teste. Preparar acesso autorizado ao serviço.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Rodar as etapas de validação no ambiente da variação e consultar uma rota pública e outra privada. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Migrações, estáticos e rotas no ambiente local | Aplicar migrações, coletar estáticos e manter as rotas privadas protegidas. |
| V02 | Serviço implantado no Render | Iniciar o serviço e atender as rotas públicas e privadas com o banco do ambiente. |

**Automação:** Funcional HTTP, Validação do ambiente implantado. **Prontidão:** A etapa hospedada requer ambiente de validação no Render.
