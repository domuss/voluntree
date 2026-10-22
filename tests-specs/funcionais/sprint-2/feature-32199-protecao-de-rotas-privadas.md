# Sprint 2 — Feature #32199: Proteção de rotas privadas

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #32208 — Proteção de rotas privadas

**Fonte:** Version `Sprint 2`; status `Closed`.

**Descrição da US:** DADO que não estou autenticado QUANDO tentar acessar uma rota protegida ENTÃO o sistema deve me redirecionar para a rota de login e não permitir meu acesso

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32684 | [back] Adicionar middleware de login do Django | Sprint 2 |
| #32685 | [back] Marcar views de criação de usuário e login como públicas | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32202 — CA01 - As rotas privadas não devem permitir acesso não autenticado | As únicas rotas públicas devem ser de cadastro de usuário, independente do tipo, e login (do app normal e do admin). | Sprint 2 | Especificado abaixo |
| #32206 — CA02 - Ao tentar acessar qualquer rota privada sem estar autenticado o usuário deve ser redirecionado para tela de login | — | Sprint 2 | Especificado abaixo |


### SPEC-S2-US32208-CA32202 — Redirecionar acesso privado sem autenticação

**Objetivo:** Redirecionar acesso privado sem autenticação.

**Origem:** CA #32202. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `INVENTÁRIO DE ROTAS`; métodos `GET/POST/DELETE`.

**Pré-condições e dados:** Sessão anônima; eventos e posts de teste existentes; inventariar todas as rotas privadas do config/urls.py e dos apps. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar diretamente a rota privada da variação sem sessão. | O conteúdo privado não é retornado e o usuário é redirecionado para login. |
| 2 | Abrir as rotas públicas de login e cadastro. | Login comum, login do admin e cadastros permanecem acessíveis sem sessão. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Home | Login |
| V02 | Listagem e detalhes de eventos | Login |
| V03 | Gestão de eventos | Login |
| V04 | Inscrições e QRCode | Login |
| V05 | Feed e ações em posts | Login |
| V06 | Admin protegido | Login do admin |

**Regra/limite:** Expandir cada grupo para cada rota e método existente no inventário da baseline; registrar uma linha por combinação executada.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#autorizacao).

### SPEC-S2-US32208-CA32206 — Redirecionar acesso privado sem autenticação

**Objetivo:** Redirecionar acesso privado sem autenticação.

**Origem:** CA #32206. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `INVENTÁRIO DE ROTAS`; métodos `GET/POST/DELETE`.

**Pré-condições e dados:** Sessão anônima; eventos e posts de teste existentes; inventariar todas as rotas privadas do config/urls.py e dos apps. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar diretamente a rota privada da variação sem sessão. | O conteúdo privado não é retornado e o usuário é redirecionado para login. |
| 2 | Abrir as rotas públicas de login e cadastro. | Login comum, login do admin e cadastros permanecem acessíveis sem sessão. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Home | Login |
| V02 | Listagem e detalhes de eventos | Login |
| V03 | Gestão de eventos | Login |
| V04 | Inscrições e QRCode | Login |
| V05 | Feed e ações em posts | Login |
| V06 | Admin protegido | Login do admin |

**Regra/limite:** Expandir cada grupo para cada rota e método existente no inventário da baseline; registrar uma linha por combinação executada.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#autorizacao).

## Complementos da revisão de 21/10/2026

### SPEC-S2-US32208-csrf-mutacoes — Recusar mutações sem CSRF válido

**Objetivo:** Recusar mutações sem CSRF válido.

**Origem:** Decisão/US/tarefa #32208. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `INVENTÁRIO DE ROTAS`; métodos `GET/POST/DELETE`.

**Pré-condições e dados:** Sessão autenticada com o perfil permitido; cliente com enforce_csrf_checks=True; dados válidos para a operação. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a mutação da variação sem token válido. | HTTP 403 pelo CSRF. |
| 2 | Conferir banco e repetir com token obtido do formulário. | A tentativa recusada não alterou dados; o controle com token segue a regra funcional da operação. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | POST criar/editar evento | 403; sem mutação |
| V02 | POST inscrição/cancelamento | 403; sem mutação |
| V03 | POST excluir post | 403; sem mutação |
| V04 | POST com _method=DELETE de evento | 403; sem mutação |

**Regra/limite:** Contrato técnico do middleware existente. Executar cada operação citada separadamente ao criar métodos; o controle positivo é obrigatório para não aprovar teste que só recebe 403 por configuração incorreta.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#autorizacao).
