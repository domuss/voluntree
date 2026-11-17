# Sprint 1 — Feature #30970: Consulta de Post no Feed

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31103 — Listagem básica no Feed

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** DADO que o usuário esteja autenticado QUANDO acessar o feed ENTÃO o sistema deve listar os posts do mais recente para o mais antigo, exibindo autor, título, conteúdo e data, e apresentar uma mensagem quando não houver publicações.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32134 | [back] Criar rota de listagem de posts | Sprint 1 |
| #32135 | [back] Criar consulta de posts ordenada por data | Sprint 1 |
| #32136 | [front] Criar template de listagem do feed | Sprint 1 |
| #32137 | [front] Criar estado de listagem vazia | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32131 — CA01 — O sistema deve exibir a listagem dos posts cadastrados, com autor, conteúdo e data de criação. | — | Sprint 1 | Especificado abaixo |
| #32132 — CA02 — A listagem deve apresentar os posts em ordem cronológica, do mais recente para o mais antigo. | — | Sprint 1 | Especificado abaixo |
| #32133 — CA03 — Quando não houver posts cadastrados, o sistema deve exibir uma mensagem informativa ao usuário. | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31103-CA32131 — Apresentar dados dos posts no feed

**Objetivo:** Apresentar dados dos posts no feed.

**Origem:** CA #32131. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `social:feed`; métodos `GET/POST`.

**Pré-condições e dados:** Clara autenticada; um post de Clara e um da ONG Casa Amiga, com conteúdos e datas distintos. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o feed. | Os posts cadastrados são apresentados. |
| 2 | Conferir autor, conteúdo e data de cada publicação. | Os três atributos correspondem ao post e ao autor corretos. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#posts).

### TC-S1-US31103-CA32132 — Ordenar o feed do mais recente ao mais antigo

**Objetivo:** Ordenar o feed do mais recente ao mais antigo.

**Origem:** CA #32132. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `social:feed`; métodos `GET/POST`.

**Pré-condições e dados:** Usuário autenticado; posts P1, P2 e P3 com datas D−2 dias, D−1 dia e D, respectivamente. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o feed. | A listagem é carregada. |
| 2 | Ler a sequência de publicações. | A sequência é P3, P2, P1. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#posts).

### TC-S1-US31103-CA32133 — Informar feed vazio

**Objetivo:** Informar feed vazio.

**Origem:** CA #32133. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `social:feed`; métodos `GET/POST`.

**Pré-condições e dados:** Usuário autenticado; nenhum post cadastrado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o feed. | A página é carregada sem erro. |
| 2 | Conferir a área de publicações. | É apresentada mensagem informativa de ausência de posts. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#posts).
