# Sprint 1 — Feature #31144: Criação de projeto Django

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31146 — Criação de projeto Django

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #31212 — CA01 - Projeto default django deve rodar | — | Sem sprint | Especificado abaixo |


### TC-S1-US31146-CA31212 — Inicializar o projeto Django

**Objetivo:** Inicializar o projeto Django.

**Origem:** CA #31212. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:login`; métodos `GET`.

**Pré-condições e dados:** Ambiente instalado conforme os arquivos do projeto; banco de teste isolado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Executar .venv/bin/python manage.py check. | A verificação de configuração termina sem erros. |
| 2 | Iniciar o servidor local e acessar o login. | O projeto inicia e atende a página sem erro interno. |

**Regra/limite:** CA presente apenas nas relações e sem Version; incluído pelo vínculo explícito com a US 31146 da Sprint 1.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato de infraestrutura](../../unitarios/README.md#infraestrutura).
