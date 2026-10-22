# Sprint 1 — Feature #30665: Acesso ao sistema com dados pessoas basicos

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31137 — Acesso ao sistema com dados pessoas basicos

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** DADO que o usuário esteja deslogado QUANDO acessar a página de login ENTÃO o sistema deve exibir o formulário de login (email e senha)

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32101 | [back] Configurar LOGIN_URL, LOGIN_REDIRECT_URL e LOGOUT_REDIRECT_URL no settings.py — atribuir os valores nessa variáveis que correspondem aos nomes dados as urls no urlpatterns no arquivo urls.py do app de user. | Sprint 1 |
| #32102 | [front] Criar template de login — template de login deve herdar do template base\_auth no app core. | Sprint 1 |
| #32103 | [front] Criar mensagem de credenciais inválidas (subtarefa de #32102) | Sprint 1 |
| #32108 | [back] criar view de login e logout com validações de erros | Sprint 1 |
| #32109 | [back] criar o arquivo de url de app e configurar arquivo de url pricipal do sistema quie fica em config para adicionar as urls do app de user | Sprint 1 |

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


### TC-S1-US31137-login — Autenticar com e-mail e senha

**Objetivo:** Autenticar com e-mail e senha.

**Origem:** US/tarefa (sem CA formal). **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:login`; métodos `GET/POST`.

**Pré-condições e dados:** Clara cadastrada e ativa com credenciais conhecidas; sessão anônima. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir login e informar e-mail e senha válidos. | O formulário de e-mail e senha aceita as credenciais. |
| 2 | Enviar e acessar uma página privada. | A sessão é iniciada e o acesso autenticado é disponibilizado. |

**Regra/limite:** A US descreve a exibição do formulário; o fluxo de autenticação também deriva das tarefas 32101 e 32108. Não substitui CAs ausentes.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#autenticacao).

### SPEC-S1-US31137-credenciais-invalidas — Informar credenciais inválidas sem autenticar

**Objetivo:** Informar credenciais inválidas sem autenticar.

**Origem:** US/tarefa (sem CA formal). **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `user:login`; métodos `GET/POST`.

**Pré-condições e dados:** Sessão anônima; Clara cadastrada e ativa com e-mail clara@example.com e senha conhecida. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar o login com as credenciais da variação. | O formulário apresenta mensagem de credenciais inválidas. |
| 2 | Tentar acessar uma página privada. | A sessão não foi autenticada e o acesso permanece restrito. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | E-mail de Clara; senha incorreta | Mensagem de erro; sem autenticação |
| V02 | E-mail inexistente; senha qualquer | Mensagem de erro; sem autenticação |

**Regra/limite:** Derivado da subtarefa 32103, filha da tarefa 32102; não cria novo CA.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#autenticacao).
