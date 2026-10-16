# Plano de testes — Sprint 2

**QR:** QR-S2. **Baseline:** preencher commit/build antes de executar. **Alocação:** campo `Version = Sprint 2` dos exports de 16/10/2026.

Aplicam-se o [processo e dados comuns](../README.md), as [pendências de fonte](../pendencias.md) e o [padrão de execução](../../tests-results/README.md). O estado Closed no OpenProject não representa aprovação em teste.

| Feature | US desta sprint | Especificação |
| --- | --- | --- |
| #30410 — Cadastro básico de organização | #31141 | [Abrir](feature-30410-cadastro-basico-de-organizacao.md) |
| #30538 — Listagem dos eventos | #31126 | [Abrir](feature-30538-listagem-dos-eventos.md) |
| #30542 — Cancelamento de inscrição | #31128 | [Abrir](feature-30542-cancelamento-de-inscricao.md) |
| #30577 — Cadastro de evento | #32210 | [Abrir](feature-30577-cadastro-de-evento.md) |
| #30579 — Consulta dos meus eventos | #32155 | [Abrir](feature-30579-consulta-dos-meus-eventos.md) |
| #30581 — Exclusão de evento | #32227 | [Abrir](feature-30581-exclusao-de-evento.md) |
| #30938 — Listagem de voluntários por evento | #31094 | [Abrir](feature-30938-listagem-de-voluntarios-por-evento.md) |
| #30939 — Listagem de organizações por evento (organizadoras) | #31098 | [Abrir](feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md) |
| #30954 — Alteração de Post | #31106 | [Abrir](feature-30954-alteracao-de-post.md) |
| #30962 — Arquivação de Post | #31107 | [Abrir](feature-30962-arquivacao-de-post.md) |
| #30971 — Consulta de Post por Usuário | #31105 | [Abrir](feature-30971-consulta-de-post-por-usuario.md) |
| #30976 — Exclusão de Comentário | #31112 | [Abrir](feature-30976-exclusao-de-comentario.md) |
| #30978 — Consulta de Comentário | #31110 | [Abrir](feature-30978-consulta-de-comentario.md) |
| #30981 — Cadastro de Comentário em Comentário | #31115 | [Abrir](feature-30981-cadastro-de-comentario-em-comentario.md) |
| #30982 — Inclusão de conta seguida | #31116 | [Abrir](feature-30982-inclusao-de-conta-seguida.md) |
| #30984 — Exclusão de conta seguida | #31117 | [Abrir](feature-30984-exclusao-de-conta-seguida.md) |
| #30988 — Listagem de contas seguidas | #31119 | [Abrir](feature-30988-listagem-de-contas-seguidas.md) |
| #30998 — Listagem de inscrições | #31129 | [Abrir](feature-30998-listagem-de-inscricoes.md) |
| #31121 — Listagem de contas (me) seguindo | #31122 | [Abrir](feature-31121-listagem-de-contas-me-seguindo.md) |
| #32199 — Proteção de rotas privadas | #32208 | [Abrir](feature-32199-protecao-de-rotas-privadas.md) |
| #32200 — Proteção de rotas específicas (org e vol) | #32209 | [Abrir](feature-32200-protecao-de-rotas-especificas-org-e-vol.md) |
| #32224 — Busca de evento | #32225 | [Abrir](feature-32224-busca-de-evento.md) |
| #32616 — Credenciamento do evento | #32622, #32680 | [Abrir](feature-32616-credenciamento-do-evento.md) |
| #32630 — Curtida em Post | #32634 | [Abrir](feature-32630-curtida-em-post.md) |
| #32647 — Consulta de Curtidas em Post | Sem US alocada; referência #32648 sem sprint | [Pendência](feature-32647-consulta-de-curtidas-em-post.md) |

**Escopo:** 25 US em 24 features, além da feature #32647 com definição pendente. A mesma feature pode reaparecer em outra sprint com US diferentes. A referência à US #32648 não a atribui à sprint 2.

**Entrada para execução:** baseline e ambiente identificados; dados de teste preparados; dependências dos casos disponíveis. **Saída:** reportar todos os casos e variações, defeitos e bloqueios; aplicar a política de build descrita em tests-results.

**Revalidação:** não há lista de bugs/melhorias exportada. Incluir IDs efetivos no relatório quando houver; reexecutar os casos afetados. A suíte unitária atual é regressão da baseline atual e não reconstrói uma build histórica desta sprint.
