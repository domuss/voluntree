# Sprint 2 — Feature #30971: Consulta de Post por Usuário

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31105 — Listagem de post do Usuário

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D24.

### TC-S2-US31105-isolamento-ordem — Listar publicações ativas da conta selecionada

**Objetivo:** Listar publicações ativas da conta selecionada.

**Origem:** US #31105 + D24; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30971. **US:** #31105.

**Contrato HTTP:** `social:user_posts / social:my_posts`; métodos `GET`.

**Pré-condições e dados:** CLARA autenticada; CASA tem posts Novo/Antigo com datas distintas, um arquivado; JOAO tem post alheio. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir social:user_posts de CASA pelo link Ver publicações da conta. | Identificação de CASA e somente seus posts ativos; Novo precede Antigo; arquivado e post de João não aparecem. |
| 2 | Abrir Minhas publicações de Clara e comparar os autores retornados. | Somente posts ativos de Clara; o alvo da consulta anterior não altera o escopo próprio. |

**Regra/limite:** D24: contrato aprovado nesta conversa. Preparar ao menos um post de Clara para a segunda verificação. Empates de created_at usam PK decrescente no binding atual.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#posts_usuario).

### SPEC-S2-US31105-paginacao — Paginar publicações sem perder o autor selecionado

**Objetivo:** Paginar publicações sem perder o autor selecionado.

**Origem:** US #31105 + D24; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30971. **US:** #31105.

**Contrato HTTP:** `social:user_posts`; métodos `GET`.

**Pré-condições e dados:** SOCIAL-PAGE: 22 posts ativos de CASA com datas distintas; um post de JOAO e um arquivado de CASA. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar a página da variação para CASA. | O subconjunto esperado é apresentado, na ordem decrescente. |
| 2 | Conferir identificação da conta, total e links de navegação. | Total de 22 ativos, duas páginas; nenhuma publicação de outra conta ou arquivada entra no conjunto. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | page=1 | 20 mais recentes, posições 22 a 03 |
| V02 | page=2 | 2 mais antigos, posições 02 e 01 |

**Regra/limite:** D24: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#posts_usuario).

### SPEC-S2-US31105-vazio-acesso — Tratar lista vazia e contas indisponíveis

**Objetivo:** Tratar lista vazia e contas indisponíveis.

**Origem:** US #31105 + D24; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30971. **US:** #31105.

**Contrato HTTP:** `social:user_posts`; métodos `GET`.

**Pré-condições e dados:** Conta CASA ativa sem posts ativos; outra conta inativa e PK inexistente. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar a conta no estado da variação. | A resposta corresponde ao estado esperado. |
| 2 | Conferir que publicações de outras contas não substituem o resultado. | Não há vazamento nem alteração de post. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Autenticado; CASA sem posts ativos | 200; identidade de CASA e mensagem de lista vazia |
| V02 | Autenticado; conta inexistente | 404 |
| V03 | Autenticado; conta inativa | 404 |
| V04 | Anônimo; conta ativa | 302 para login |

**Regra/limite:** D24: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#posts_usuario).
