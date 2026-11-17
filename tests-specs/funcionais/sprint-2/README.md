# Plano de testes — Sprint 2

**QR:** QR-S2. **Fontes:** exports de 21/10/2026, campo Version. **Baseline para automação:** informar commit/build antes de executar.

[Visão geral](../../README.md) · [Regras aprovadas](../README.md#regras-aprovadas) · [Contratos funcionais](../README.md)

| Feature | US da fonte nesta sprint | Situação do plano | Especificação |
| --- | --- | --- | --- |
| #30410 — Cadastro básico de organização | #31141 | Pronto para criar testes | [Abrir](feature-30410-cadastro-basico-de-organizacao.md) |
| #30538 — Listagem dos eventos | #31126 | Pronto para criar testes | [Abrir](feature-30538-listagem-dos-eventos.md) |
| #30542 — Cancelamento de  inscrição | #31128 | Pronto para criar testes | [Abrir](feature-30542-cancelamento-de-inscricao.md) |
| #30577 — Cadastro de evento | #32210 | Pronto para criar testes | [Abrir](feature-30577-cadastro-de-evento.md) |
| #30579 — Consulta dos meus eventos | #32155 | Pronto para criar testes | [Abrir](feature-30579-consulta-dos-meus-eventos.md) |
| #30581 — Exclusão de evento | #32227 | Pronto para criar testes | [Abrir](feature-30581-exclusao-de-evento.md) |
| #30582 — Alteração de evento | Revalidação de #31135 da Sprint 1 | Pronto para criar testes | [Abrir](feature-30582-alteracao-de-evento.md) |
| #30938 — Listagem de voluntários por evento | #31094 | Pronto para criar testes | [Abrir](feature-30938-listagem-de-voluntarios-por-evento.md) |
| #30939 — Listagem de organizações por evento (organizadoras) | #31098 | Pronto para criar testes | [Abrir](feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md) |
| #30954 — Alteração de Post | #31106  | Pronto por decisão aprovada D23–D30 | [Abrir](feature-30954-alteracao-de-post.md) |
| #30962 — Arquivação de Post | #31107  | Pronto por decisão aprovada D23–D30 | [Abrir](feature-30962-arquivacao-de-post.md) |
| #30971 — Consulta de Post por Usuário | #31105  | Pronto por decisão aprovada D23–D30 | [Abrir](feature-30971-consulta-de-post-por-usuario.md) |
| #30976 — Exclusão de Comentário | #31112  | Pronto por decisão aprovada D23–D30 | [Abrir](feature-30976-exclusao-de-comentario.md) |
| #30978 — Consulta de Comentário | #31110  | Pronto por decisão aprovada D23–D30 | [Abrir](feature-30978-consulta-de-comentario.md) |
| #30981 — Cadastro de Comentário em Comentário | #31115  | Pronto por decisão aprovada D23–D30 | [Abrir](feature-30981-cadastro-de-comentario-em-comentario.md) |
| #30982 — Inclusão de conta seguida | #31116 | Pronto; binding real conferido | [Abrir](feature-30982-inclusao-de-conta-seguida.md) |
| #30998 — Listagem de inscrições | #31129 | Pronto para criar testes | [Abrir](feature-30998-listagem-de-inscricoes.md) |
| #32199 — Proteção de rotas privadas | #32208 | Pronto para criar testes | [Abrir](feature-32199-protecao-de-rotas-privadas.md) |
| #32200 — Proteção de rotas específicas (org e vol) | #32209 | Pronto para criar testes | [Abrir](feature-32200-protecao-de-rotas-especificas-org-e-vol.md) |
| #32224 — Busca de evento | #32225 | Pronto para criar testes | [Abrir](feature-32224-busca-de-evento.md) |
| #32616 — Credenciamento do evento | #32622, #32680 | Pronto para criar testes | [Abrir](feature-32616-credenciamento-do-evento.md) |
| #32630 — Curtida em Post | #32634 | Pronto; binding real conferido | [Abrir](feature-32630-curtida-em-post.md) |
| #32647 — Consulta de Curtidas em Post | US #32648 sem sprint; contrato aprovado D30 | Pronto por decisão aprovada D23–D30 | [Abrir](feature-32647-consulta-de-curtidas-em-post.md) |

**Portfólio da fonte:** 22 US alocadas. **Plano implementável:** 22 US alocadas ativas; 82 casos; 229 itens de execução ao contar variações.

Além das US da fonte, há confirmação de 5 bugs e 3 melhorias desta sprint. A feature #30582 reaparece para revalidar edição de evento; isso não move sua US da sprint 1. As US #31117/#31119/#31122 foram movidas para a próxima sprint pelo usuário. Seguir e curtir permanecem nesta sprint, agora com bindings reais. D22–D30 reabriram os itens antes adiados e aprovaram suas regras. A referência #32648 acrescenta 3 casos/8 itens sem sprint, fora dos totais alocados acima.

**Entrada:** especificações e regras aprovadas disponíveis, fixture e relógio preparados, camada e ambiente identificados. **Execução:** seguir cada variação e contrato; registrar por camada. Todos os testes novos permanecem Não executados. Closed no export não é aprovação de teste.

**Saída da implementação:** cada caso/variação/camada vinculado a método real, sem placeholder, com resultado/evidência. Bugs e melhorias usam confirmação; itens movidos para próxima sprint não entram no denominador. Aprovação da build depende de MTP e execução efetiva, não da existência destas specs.

## Jornadas entre features

Quatro [jornadas transversais](jornadas-transversais.md) complementam os testes focados: gestão do evento, participação com cancelamento, QRCode/presença e ciclo social. Integram os 82 casos acima e revalidam funcionalidades da sprint 1 sem realocar US. Cada jornada tem um único resultado por execução, ainda que cubra várias features. Ver [organização dos testes funcionais](../README.md).
