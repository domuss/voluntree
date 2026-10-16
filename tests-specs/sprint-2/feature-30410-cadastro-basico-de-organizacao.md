# Sprint 2 — Feature #30410: Cadastro básico de organização

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31141 — Cadastro básico de organização

**Fonte:** Version `Sprint 2`; status `New`; prioridade `Normal`.

**Descrição da US:** DADO que o usuário esteja deslogado QUANDO acessar a página de singup de ong ENTÃO o sistema deve exibir o formulário de cadastro

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32631 | [back] criar view e rotas de singup | Sprint 2 |
| #32632 | [front] criar tela de singup | Sprint 2 |
| #32633 | [back] criar forms | Sprint 2 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S2-US31141-cadastro — Exibir e enviar cadastro de organização

**Objetivo:** Exibir e enviar cadastro de organização.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Sessão anônima; Casa Amiga, e-mail novo ong@example.com, CNPJ de teste válido 11222333000181 e senha de teste forte. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir cadastro de organização. | O formulário de cadastro da organização é apresentado. |
| 2 | Preencher dados válidos e enviar. | O cadastro cria o usuário e o perfil de organização. |

**Observação:** Exibição derivada da US; envio derivado das tarefas 32631–32633. Regras de validação ainda sem CA formal.
