# Sprint 2 — Feature #32199: Proteção de rotas privadas

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32208 — Proteção de rotas privadas

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Normal`.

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

**Origem:** CA #32202. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Sessão anônima; eventos e posts de teste existentes; inventariar todas as rotas privadas do config/urls.py e dos apps. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar diretamente a rota privada da variação sem sessão. | O conteúdo privado não é retornado e o usuário é redirecionado para login. |
| 2 | Abrir as rotas públicas de login e cadastro. | Login comum, login do admin e cadastros permanecem acessíveis sem sessão. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Home | Login |
| V02 | Listagem e detalhes de eventos | Login |
| V03 | Gestão de eventos | Login |
| V04 | Inscrições e QRCode | Login |
| V05 | Feed e ações em posts | Login |
| V06 | Admin protegido | Login do admin |

**Observação:** Expandir cada grupo para cada rota e método existente no inventário da baseline; registrar uma linha por combinação executada.

### SPEC-S2-US32208-CA32206 — Redirecionar acesso privado sem autenticação

**Objetivo:** Redirecionar acesso privado sem autenticação.

**Origem:** CA #32206. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Sessão anônima; eventos e posts de teste existentes; inventariar todas as rotas privadas do config/urls.py e dos apps. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar diretamente a rota privada da variação sem sessão. | O conteúdo privado não é retornado e o usuário é redirecionado para login. |
| 2 | Abrir as rotas públicas de login e cadastro. | Login comum, login do admin e cadastros permanecem acessíveis sem sessão. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Home | Login |
| V02 | Listagem e detalhes de eventos | Login |
| V03 | Gestão de eventos | Login |
| V04 | Inscrições e QRCode | Login |
| V05 | Feed e ações em posts | Login |
| V06 | Admin protegido | Login do admin |

**Observação:** Expandir cada grupo para cada rota e método existente no inventário da baseline; registrar uma linha por combinação executada.
