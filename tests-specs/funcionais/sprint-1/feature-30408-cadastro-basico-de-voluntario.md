# Sprint 1 — Feature #30408: Cadastro básico de voluntário

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31140 — Cadastro básico de voluntário

**Fonte:** Version `Sprint 1`; status `Closed`.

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

**Origem:** US/tarefa (sem CA formal). **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:signup_volunteer`; métodos `GET/POST`.

**Pré-condições e dados:** Sessão anônima; nome Clara, e-mail novo clara@example.com, CPF de teste válido 52998224725, senha de teste forte e confirmação igual. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir cadastro de voluntário, preencher os dados e enviar. | O formulário aceita dados válidos. |
| 2 | Consultar o cadastro criado. | Existe usuário vinculado ao perfil de voluntário com os dados fornecidos. |

**Regra/limite:** Cenário derivado das tarefas 32095–32100; a US não possui descrição nem CAs exportados. Confirmar regras de campos e validação.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#cadastros).

## Complementos da revisão de 21/10/2026

### SPEC-S1-US31140-validacoes-cadastro — Rejeitar cadastro inválido de voluntário

**Objetivo:** Rejeitar cadastro inválido de voluntário.

**Origem:** Task #32100. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:signup_volunteer`; métodos `GET/POST`.

**Pré-condições e dados:** Clara já cadastrada; formulário NOVO válido, alterando somente o campo indicado; guardar contagens de User e Volunteer. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Validar o formulário e enviar o cadastro com a entrada da variação. | Formulário inválido; resposta HTTP 200 com erro associado ao campo indicado. |
| 2 | Consultar usuários e perfis. | Nenhum usuário/perfil parcial foi criado e as contagens originais permanecem. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | CPF = 11111111111 | Erro em cpf |
| V02 | CPF = CPF de Clara | Erro em cpf |
| V03 | E-mail = CLARA@EXAMPLE.COM | Erro em email |
| V04 | username vazio | Erro em username |
| V05 | Confirmação diferente da senha | Erro em password2 |
| V06 | Senha e confirmação = 123 | Erro de senha |
| V07 | Nome vazio | Erro em name |
| V08 | E-mail = sem-arroba | Erro em email |

**Regra/limite:** Derivado da tarefa de exibição de erros e dos formulários locais; não testar senha em texto no banco nem criar CA externo.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#cadastros).
