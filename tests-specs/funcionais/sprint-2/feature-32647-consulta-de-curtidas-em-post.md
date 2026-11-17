# Feature #32647 — Consulta de curtidas em post

[Plano da Sprint 2](README.md) · [Decisões](../README.md#regras-aprovadas) · [Contratos](../README.md#curtidas_consulta)

**Fonte:** feature na Sprint 2; US #32648 sem Version, descrição ou CAs. **Plano:** referência sem sprint; D22/D30 reabrem e aprovam o contrato sem atribuir sprint à US. Os casos abaixo são derivados de decisão explícita, não CAs exportados.

**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D30.

### TC-REF-US32648-identidade — Consultar quem curtiu sem expor dados privados

**Objetivo:** Consultar quem curtiu sem expor dados privados.

**Origem:** US #32648 + D30; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32647. **US:** #32648.

**Contrato HTTP:** `social:post_likes / social:post_detail`; métodos `GET`.

**Pré-condições e dados:** CLARA autenticada; post de CASA com curtidas de CASA e JOAO em instantes distintos; conta com foto e outra sem foto. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a lista pelo contador do post, com JavaScript ativo. | Modal Curtidas abre; mostra nomes, foto quando houver e link para publicações, mais recente primeiro. |
| 2 | Conferir dados e seguir o link; repetir a consulta pela página alternativa sem JS. | Lista e JSON não expõem e-mail/documentos; link aponta para a conta correta; página alternativa mostra a mesma lista. |

**Regra/limite:** D30: contrato aprovado nesta conversa. Feature #32647 está na Sprint 2; US #32648 sem Version. Local do arquivo não atribui sprint à US.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#curtidas_consulta).

### SPEC-REF-US32648-paginacao — Paginar curtidas mantendo escopo e ordem

**Objetivo:** Paginar curtidas mantendo escopo e ordem.

**Origem:** US #32648 + D30; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32647. **US:** #32648.

**Contrato HTTP:** `social:post_likes`; métodos `GET`.

**Pré-condições e dados:** SOCIAL-LIKES: 22 usuários distintos curtiram o post, em instantes distintos; outro post tem outra curtida. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a página da variação no modal e pela API JSON. | Itens esperados, na ordem decrescente de created_at/PK. |
| 2 | Conferir total, links e escopo. | count=22, num_pages=2; a curtida de outro post não aparece nem entra no total. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | page=1 | 20 curtidas mais recentes |
| V02 | page=2 | 2 curtidas mais antigas |

**Regra/limite:** D30: contrato aprovado nesta conversa. Feature #32647 está na Sprint 2; US #32648 sem Version. Local do arquivo não atribui sprint à US.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#curtidas_consulta).

### SPEC-REF-US32648-acesso-vazio — Exibir vazio e proteger consulta de curtidas

**Objetivo:** Exibir vazio e proteger consulta de curtidas.

**Origem:** US #32648 + D30; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #32647. **US:** #32648.

**Contrato HTTP:** `social:post_likes`; métodos `GET/POST`.

**Pré-condições e dados:** Post ativo sem curtidas; post arquivado de CASA; PK inexistente; CLARA como terceira. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar no estado da variação. | Resposta/estado vazio conforme esperado. |
| 2 | Conferir dados e persistência. | Nenhuma curtida é criada/removida; não há lista privada em resposta recusada. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | CLARA; post ativo sem curtidas | 200; results=[] e mensagem vazia |
| V02 | Anônimo; GET post ativo | 302 para login |
| V03 | CLARA; post inexistente | 404 |
| V04 | CLARA; post arquivado de CASA | 404 |
| V05 | Autenticado; POST na consulta | 405 |

**Regra/limite:** D30: contrato aprovado nesta conversa. Feature #32647 está na Sprint 2; US #32648 sem Version. Local do arquivo não atribui sprint à US.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#curtidas_consulta).
