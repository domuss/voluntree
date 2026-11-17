# Sprint 2 — Feature #30981: Cadastro de Comentário em Comentário

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31115 — Cadastro de Comentário em Comentário

**Fonte:** Version `Sprint 2`; status `New`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.


**Escopo reaberto:** D22 substitui o adiamento D07; regras aprovadas individualmente em D28.

### TC-S2-US31115-comentar-responder — Criar comentário e respostas com autor da sessão

**Objetivo:** Criar comentário e respostas com autor da sessão.

**Origem:** US #31115 + D28; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30981. **US:** #31115.

**Contrato HTTP:** `social:add_comment / social:post_detail`; métodos `GET/POST`.

**Pré-condições e dados:** CLARA autenticada; post ativo de CASA sem comentários. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Como Clara, comentar Apoio confirmado com espaços nas bordas, enviando também author adulterado no HTTP. | Comentário raiz persistido sem espaços; autor é Clara; JSON 201 com id/parent_id/count/page ou 302 para detalhe/página/âncora. |
| 2 | Como Casa, responder ao comentário; como Clara, responder à resposta. | Pai e post corretos em cada vínculo; três comentários ativos; autores correspondem a cada sessão. |
| 3 | Conferir respostas no navegador e recarregar. | Árvore/identidade/texto persistem; contexto de resposta aponta o pai correto; contador reflete 3. |

**Regra/limite:** D28: contrato aprovado nesta conversa. A criação de comentário raiz é suporte explicitamente aprovado em D28; não há US adicional inventada. Somente parent_id/parent e content são entradas aceitas; autoria/post vêm da sessão e URL.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#comentarios_criacao).

### SPEC-S2-US31115-validacao — Recusar texto e parentesco inválidos

**Objetivo:** Recusar texto e parentesco inválidos.

**Origem:** US #31115 + D28; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30981. **US:** #31115.

**Contrato HTTP:** `social:add_comment`; métodos `POST`.

**Pré-condições e dados:** CLARA autenticada; post ativo, pai ativo do mesmo post, pai de outro post e pai excluído. Para negativos de conteúdo, parent válido ou vazio. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a tentativa da variação. | Erro do campo ou recusa de parentesco conforme esperado. |
| 2 | Consultar comentários, pai e contador. | Não há comentário novo nem incremento; estado original preservado. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | content vazio | 400; erro em content |
| V02 | content somente espaços | 400; erro em content |
| V03 | content com 1001 caracteres | 400; erro em content |
| V04 | parent_id pertence a outro post | 404 |
| V05 | parent_id aponta comentário excluído | 404 |
| V06 | parent_id inválido: texto, negativo ou dígito não ASCII; executar separadamente | 400 |

**Regra/limite:** D28: contrato aprovado nesta conversa. JSON usa errors de formulário; formulário comum renderiza detalhe com status 400. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps. V03–V06 usam somente HTTP: comprimento excedido e IDs de pais adulterados não são entradas do fluxo normal da interface. O navegador cobre texto obrigatório, escolha de respostas válidas e contexto no cenário positivo.

**Automação:** Funcional HTTP, Funcional navegador. [Contrato](../README.md#comentarios_criacao).

**Camadas específicas por variação:** V03: Funcional HTTP; V04: Funcional HTTP; V05: Funcional HTTP; V06: Funcional HTTP.

### SPEC-S2-US31115-acesso-limites — Proteger criação e aceitar limites válidos

**Objetivo:** Proteger criação e aceitar limites válidos.

**Origem:** US #31115 + D28; sem CA formal no export. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30981. **US:** #31115.

**Contrato HTTP:** `social:add_comment`; métodos `POST`.

**Pré-condições e dados:** Post de CASA ativo ou arquivado; comentário inicial válido; tokens reais no controle positivo. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar requisição da variação. | Resultado corresponde ao limite ou à recusa. |
| 2 | Conferir registros e contador. | Sucesso cria um registro do ator e incrementa uma vez; recusa não altera o estado. |

Restaurar o estado antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Texto com 1 caractere | 201 JSON; comentário criado |
| V02 | Texto com exatamente 1000 caracteres | 201 JSON; comentário criado |
| V03 | Anônimo; POST válido | 302 para login |
| V04 | Autenticado; post arquivado | 404 |
| V05 | Autenticado; post inexistente | 404 |
| V06 | Autenticado; CSRF ausente/inválido com enforce_csrf_checks=True | 403 |

**Regra/limite:** D28: contrato aprovado nesta conversa. Restaurar a massa antes de cada variação; tokens e PKs devem ser reais. Negativo HTTP usa controle positivo autorizado com os mesmos dados. Browser usa JS real e resposta por condição, sem sleeps.

**Automação:** Funcional HTTP. [Contrato](../README.md#comentarios_criacao).
