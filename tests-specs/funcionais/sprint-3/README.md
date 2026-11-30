# Plano de testes — Sprint 3

**Período:** 29/10/2026 a 30/11/2026. **Fontes:** especificação fornecida por Davi e export do OpenProject de 30/11/2026 às 19h22, com 14 páginas. O export lista tipo, ID, assunto, estado, atribuição e prioridade. [Sprint 3 no OpenProject](https://200.129.79.50:8104/versions/553).

[Visão geral](../../README.md) · [Convenções e dados](../README.md) · [Plano unitário](../../unitarios/sprint-3.md) · [Relatório da Sprint 3](../../../reports/sprint-3.md)

## Especificações por feature

| Feature | US, melhorias e bugs | Situação do plano | Atribuição | Especificação |
| --- | --- | --- | --- | --- |
| #30420 — Alteração dos dados do perfil | #31100; melhoria #34307 | Admin disponível; edição pela aplicação pendente | Clara Almeida | [Abrir](feature-30420-alteracao-dos-dados-do-perfil.md) |
| #30577 — Cadastro de evento | #34940; melhoria #33376 | Revalidação executada | Arthur Araújo | [Abrir](feature-30577-cadastro-de-evento.md) |
| #30579 — Consulta dos meus eventos | #34669 | HTTP executado; desistência no navegador pendente | Arthur Araújo | [Abrir](feature-30579-consulta-dos-meus-eventos.md) |
| #30667 — Acesso ao sistema pelo Google | #31139 | Fluxos com provedor simulado executados | Arthur Araújo | [Abrir](feature-30667-acesso-ao-sistema-pelo-google.md) |
| #30909 — Consulta de perfil de usuário | #31096, #31097; melhoria #34306 | Consulta básica disponível; fluxos sociais pendentes | Clara Almeida | [Abrir](feature-30909-consulta-de-perfil-de-usuario.md) |
| #30938 — Listagem de voluntários por evento | #31095 | Consulta básica disponível; paginação pendente | Clara Almeida | [Abrir](feature-30938-listagem-de-voluntarios-por-evento.md) |
| #30939 — Listagem de organizações por evento (organizadoras) | #31099 | Consulta básica disponível; paginação pendente | Clara Almeida | [Abrir](feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md) |
| #30963 — Exclusão de Post | #31109 | Arquivamento e restauração executados no HTTP | Mariana Sarinho | [Abrir](feature-30963-exclusao-de-post.md) |
| #30970 — Consulta de Post no Feed | #31104 | HTTP executado | Mariana Sarinho | [Abrir](feature-30970-consulta-de-post-no-feed.md) |
| #30978 — Consulta de Comentário | #31111 | HTTP executado | Mariana Sarinho | [Abrir](feature-30978-consulta-de-comentario.md) |
| #30984 — Exclusão de conta seguida | #31117, #31118 | Remoção de seguimento pendente | Clara Almeida | [Abrir](feature-30984-exclusao-de-conta-seguida.md) |
| #30988 — Listagem de contas seguidas | #31119, #31120 | Listagem pendente | Clara Almeida | [Abrir](feature-30988-listagem-de-contas-seguidas.md) |
| #30998 — Listagem de inscrições | #35085; melhoria #33377 | HTTP e navegador executados | Davi Leite Alencar Bezerra | [Abrir](feature-30998-listagem-de-inscricoes.md) |
| #31121 — Listagem de contas (me) seguindo | #31122, #31123 | Listagem pendente | Clara Almeida | [Abrir](feature-31121-listagem-de-contas-me-seguindo.md) |
| #31144 — Criação de projeto Django | #36984 | Configuração local verificada; serviço Render pendente | Arthur Araújo | [Abrir](feature-31144-criacao-de-projeto-django.md) |
| #32224 — Busca de evento | #34655; melhoria #33370 | Busca executada no PostgreSQL | Arthur Araújo | [Abrir](feature-32224-busca-de-evento.md) |
| #32616 — Credenciamento do evento | #34668, #34670; bug #33378 | HTTP executado; leitor de câmera pendente | Arthur Araújo | [Abrir](feature-32616-credenciamento-do-evento.md) |
| #34974 — Permitir que voluntários marquem interesse em eventos | #34978, #34990 | HTTP executado | Mariana Sarinho | [Abrir](feature-34974-interesse-em-eventos.md) |
| #35019 — Doações via Pix para ONGs | #35020, #35021 | HTTP e navegador executados | Davi Leite Alencar Bezerra | [Abrir](feature-35019-doacoes-via-pix.md) |

As 19 especificações registram 68 casos funcionais. O agrupamento de #34668 e #34670 em #32616, de #34669 em #30579, de #36984 em #31144 e da melhoria #33377 em #30998 segue os fluxos testados. O export PDF lista os pacotes e as atribuições, com a hierarquia e a versão de cada pacote fora das colunas exportadas.

Para histórias com atribuição em branco, o vínculo com a pessoa vem das tarefas do mesmo fluxo. A US #31138, acesso pelo Facebook, permanece como referência sem atribuição ou tarefas no export. A melhoria #33377 tem versão Sprint 3; a US #35085 e as duas tarefas vinculadas têm o campo Versão em branco.

## Execução

**Entrada:** registrar a baseline da aplicação, preparar as contas e os eventos das fixtures e identificar a camada de cada verificação. As variações são independentes e os casos compartilhados pelas duas histórias de Pix usam o mesmo ID.

**Saída:** registrar caso, variação, camada, resultado e evidência da execução. O relatório indica quais passos foram verificados pelo cliente HTTP e quais foram executados no navegador.
