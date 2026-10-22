# Sprint 2 — Feature #30410: Cadastro básico de organização

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31141 — Cadastro básico de organização

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** DADO que o usuário esteja deslogado QUANDO acessar a página de singup de ong ENTÃO o sistema deve exibir o formulário de cadastro

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32631 | [back] criar view e rotas de singup | Sprint 2 |
| #32632 | [front] criar tela de singup | Sprint 2 |
| #32633 | [back] criar forms | Sprint 2 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S2-US31141-cadastro — Exibir e enviar cadastro de organização

**Objetivo:** Exibir e enviar cadastro de organização.

**Origem:** US/tarefa (sem CA formal). **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:signup_organization`; métodos `GET/POST`.

**Pré-condições e dados:** Sessão anônima; Casa Amiga, e-mail novo ong@example.com, CNPJ de teste válido 11222333000181 e senha de teste forte. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir cadastro de organização. | O formulário de cadastro da organização é apresentado. |
| 2 | Preencher dados válidos e enviar. | O cadastro cria o usuário e o perfil de organização. |

**Regra/limite:** Exibição derivada da US; envio derivado das tarefas 32631–32633. Regras de validação ainda sem CA formal.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#cadastros).

## Complementos da revisão de 21/10/2026

### SPEC-S2-US31141-validacoes-cadastro — Rejeitar cadastro inválido de organização

**Objetivo:** Rejeitar cadastro inválido de organização.

**Origem:** Task #32633. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:signup_organization`; métodos `GET/POST`.

**Pré-condições e dados:** Casa Amiga existente; formulário NOVO válido; mudar somente a entrada da variação; guardar contagens de User e Organization. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Validar o formulário e enviar o cadastro. | Resposta 200 com erro no campo correspondente; formulário não salva. |
| 2 | Consultar usuários e organizações. | Nenhum usuário/perfil parcial é persistido. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | CNPJ = 11111111111111 | Erro em cnpj |
| V02 | CNPJ = CNPJ de Casa Amiga | Erro em cnpj |
| V03 | E-mail = ONG@EXAMPLE.COM | Erro em email |
| V04 | Confirmação diferente da senha | Erro em password2 |
| V05 | username vazio | Erro em username |
| V06 | Senha e confirmação = 123 | Erro de senha |
| V07 | CASA armazenada sem máscara (11222333000181); enviar 11.222.333/0001-81 | Erro em cnpj; nenhuma criação parcial |
| V08 | CASA armazenada com máscara (11.222.333/0001-81); enviar 11222333000181 | Erro em cnpj; nenhuma criação parcial |

**Regra/limite:** Contrato de regressão dos formulários locais e da tarefa de criação do form; sem alterar o texto da US.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#cadastros).
