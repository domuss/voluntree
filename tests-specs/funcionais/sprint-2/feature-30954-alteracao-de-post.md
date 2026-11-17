# Sprint 2 — Feature #30954: Alteração de Post

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31106 — Alteração de post

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D25.

### TC-S2-US31106-edicao — Editar publicação preservando identidade e criação

**Objetivo:** Editar publicação preservando identidade e criação.

**Origem:** US #31106 + D25; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30954. **US:** #31106.

**Contrato HTTP:** `social:edit_post / social:feed / social:post_detail`; métodos `GET/POST/PATCH`.

**Pré-condições e dados:** CASA autenticada, autora de post ativo; guardar PK, author_id e created_at. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | No menu do próprio post, abrir Editar publicação e conferir os valores carregados. | Modal identificável com título/texto atuais; requisição de carregamento não altera o banco. |
| 2 | Salvar título Atualizado e texto Novo conteúdo, com espaços nas bordas. | Os valores persistem sem espaços nas bordas; PK, autoria e created_at não mudam; updated_at acompanha o relógio controlado. |
| 3 | Conferir cartão e recarregar feed/detalhe; repetir a edição pela página alternativa sem JavaScript. | Modal fecha e cartão atualiza; recarga preserva os dados. Formulário alternativo salva e retorna aos detalhes. |

**Regra/limite:** D25: contrato aprovado nesta conversa. No HTTP: GET JSON 200 id/title/content; PATCH JSON 200; POST HTML 302 ao detalhe. No navegador, avaliar alteração sem navegação na edição pelo modal.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#post_edicao).

### TC-S2-US31106-cancelar — Cancelar edição sem salvar alterações

**Objetivo:** Cancelar edição sem salvar alterações.

**Origem:** US #31106 + D25; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30954. **US:** #31106.

**Contrato HTTP:** `social:edit_post`; métodos `GET`.

**Pré-condições e dados:** Autor autenticado com post ativo; valores originais guardados. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir modal, modificar título/texto e clicar Cancelar. | Modal fecha; não é enviada mutação. |
| 2 | Reabrir e recarregar a página. | Valores e autoria originais permanecem; nenhum feedback de salvamento aparece. |

**Regra/limite:** D25: contrato aprovado nesta conversa.

**Automação:** Funcional navegador. [Contrato](../README.md#post_edicao).

### SPEC-S2-US31106-validacao — Rejeitar edição inválida sem gravação parcial

**Objetivo:** Rejeitar edição inválida sem gravação parcial.

**Origem:** US #31106 + D25; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30954. **US:** #31106.

**Contrato HTTP:** `social:edit_post`; métodos `POST/PUT/PATCH`.

**Pré-condições e dados:** Autor autenticado; post ativo com valores originais; demais campos válidos. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a alteração inválida da variação. | O campo/erro correspondente é apresentado; a operação não é aceita. |
| 2 | Reconsultar o post e o feed. | Título, texto, autor e created_at originais permanecem; modal permite corrigir e reenviar. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | title somente espaços | Erro em title |
| V02 | content somente espaços | Erro em content |
| V03 | title com 151 caracteres | Erro em title |
| V04 | content com 1001 caracteres | Erro em content |
| V05 | PUT JSON sem title | 400 JSON; erro em title |
| V06 | PUT JSON sem content | 400 JSON; erro em content |
| V07 | PATCH com corpo JSON truncado, lista ou null; executar cada corpo | 400; erro de corpo inválido |

**Regra/limite:** D25: contrato aprovado nesta conversa. Form inválido POST HTML retorna 400; JSON retorna 400/errors. No browser, validar bloqueio nativo dos limites sem forçar submissão; recusa servidor é verificada por HTTP. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps. V03/V04 usam somente HTTP: a recusa de comprimento excedido é do servidor. O navegador valida maxlength no fluxo de edição, sem enviar um valor que a interface impede digitar.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#post_edicao).

**Camadas específicas por variação:** V03: Funcional HTTP; V04: Funcional HTTP; V05: Funcional HTTP; V06: Funcional HTTP; V07: Funcional HTTP.

### SPEC-S2-US31106-transporte — Preservar campos omitidos no PATCH e ignorar autoria adulterada

**Objetivo:** Preservar campos omitidos no PATCH e ignorar autoria adulterada.

**Origem:** US #31106 + D25; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30954. **US:** #31106.

**Contrato HTTP:** `social:edit_post`; métodos `PUT/PATCH/POST`.

**Pré-condições e dados:** Autor autenticado; post ativo com conteúdo Original; IDs de outro autor conhecidos. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a alteração pelo transporte da variação, incluindo author de outra conta. | Somente campos editáveis enviados são aplicados. |
| 2 | Reconsultar registro, feed e detalhe. | Autoria/PK/created_at permanecem; campos omitidos no PATCH não são apagados. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | PUT application/json com title/content válidos | 200 JSON; ambos campos substituídos |
| V02 | PATCH application/json somente title | 200 JSON; content Original preservado |
| V03 | PATCH application/x-www-form-urlencoded somente content | 200 JSON; title preservado |
| V04 | POST formulário com _method=PATCH e somente title | 200 JSON; conteúdo preservado pelo middleware |

**Regra/limite:** D25: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP. [Contrato](../README.md#post_edicao).

### SPEC-S2-US31106-autorizacao — Proteger edição de publicação

**Objetivo:** Proteger edição de publicação.

**Origem:** US #31106 + D25; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30954. **US:** #31106.

**Contrato HTTP:** `social:edit_post`; métodos `GET/POST/PUT/PATCH`.

**Pré-condições e dados:** Post ativo de CASA; CLARA como terceira; outro post arquivado; dados válidos. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acessar a edição no estado da variação. | Recusa e resposta explícita conforme o contrato. |
| 2 | Conferir registro e apresentação para o terceiro. | Nenhum campo muda; terceiro não recebe ação de editar no cartão. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | CLARA; GET JSON no post de CASA | 403/error com mensagem de permissão |
| V02 | CLARA; POST no post de CASA | 403; preservado |
| V03 | CLARA; PUT JSON válido no post de CASA | 403; preservado |
| V04 | CLARA; PATCH JSON válido no post de CASA | 403; preservado |
| V05 | CASA; editar próprio post arquivado | 404; preservado |
| V06 | Anônimo; mutação em post ativo | 302 para login; preservado |
| V07 | CASA; PATCH sem CSRF válido com verificações ativadas | 403; preservado |

**Regra/limite:** D25: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP. [Contrato](../README.md#post_edicao).
