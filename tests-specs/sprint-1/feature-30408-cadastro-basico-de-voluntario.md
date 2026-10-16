# Sprint 1 — Feature #30408: Cadastro básico de voluntário

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31140 — Cadastro básico de voluntário

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32095 | [back] Criar formulário de cadastro de voluntário em user/forms.py | Sprint 1 |
| #32096 | [back] Criar user/urls.py e incluir em config/urls.py | Sprint 1 |
| #32097 | [back] Criar view e rota de cadastro de voluntário | Sprint 1 |
| #32098 | [front] Criar template base_auth do projeto | Sprint 1 |
| #32099 | [front] Criar tela de cadastro de voluntário | Sprint 1 |
| #32100 | [front] Criar exibição de erros de validação no formulário | Sprint 1 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S1-US31140-cadastro — Cadastrar voluntário pelo formulário

**Objetivo:** Cadastrar voluntário pelo formulário.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Sessão anônima; nome Clara, e-mail novo clara@example.com, CPF de teste válido 52998224725, senha de teste forte e confirmação igual. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir cadastro de voluntário, preencher os dados e enviar. | O formulário aceita dados válidos. |
| 2 | Consultar o cadastro criado. | Existe usuário vinculado ao perfil de voluntário com os dados fornecidos. |

**Observação:** Cenário derivado das tarefas 32095–32100; a US não possui descrição nem CAs exportados. Confirmar regras de campos e validação.
