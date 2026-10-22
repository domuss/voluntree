# Sprint 1 — Feature #30963: Exclusão de Post

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #31108 — Exclusão de Post

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** DADO que o usuário esteja autenticado e seja o autor de um post QUANDO solicitar a exclusão do post e confirmar a ação ENTÃO o sistema deve remover definitivamente o post, impedir a exclusão por outros usuários e redirecionar o autor para o feed.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32396 | [back] Criar rota e view para excluir post via POST | Sprint 1 |
| #32397 | [back] Validar que somente o autor pode excluir o post | Sprint 1 |
| #32398 | [front] Adicionar botão e confirmação de exclusão no feed | Sprint 1 |
| #32399 | [test] Testar exclusão, autorização e método HTTP | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32400 — CA01 - Apenas o autor pode excluir o próprio post | — | Sprint 1 | Especificado abaixo |
| #32401 — CA02 - A exclusão deve exigir confirmação | — | Sprint 1 | Especificado abaixo |
| #32402 — CA03 - A exclusão deve ser realizada somente por POST | — | Sprint 1 | Especificado abaixo |
| #32403 — CA04 - Após confirmar, o post deve ser removido definitivamente | — | Sprint 1 | Especificado abaixo |
| #32404 — CA05 - Outro usuário não pode excluir o post | — | Sprint 1 | Especificado abaixo |
| #32405 — CA06 - Após excluir, o usuário deve retornar ao feed | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31108-CA32401 — Confirmar exclusão de post

**Objetivo:** Confirmar exclusão de post.

**Origem:** CA #32401. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `social:delete_post`; métodos `GET/POST`.

**Pré-condições e dados:** Clara autenticada e autora do post Ação solidária; navegador com JavaScript habilitado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Clicar em excluir o próprio post e cancelar a confirmação. | A confirmação é exibida e o post permanece. |
| 2 | Repetir a ação e confirmar. | O post é removido somente após confirmar. |

**Automação:** Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#posts).

### SPEC-S1-US31108-CA32402 — Restringir exclusão de post ao método POST

**Objetivo:** Restringir exclusão de post ao método POST.

**Origem:** CA #32402. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `social:delete_post`; métodos `GET/POST`.

**Pré-condições e dados:** Clara autenticada e autora de um post; recriar o post antes de cada variação. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar a requisição da variação à rota de exclusão do post próprio. | A rota trata o método conforme o resultado da variação. |
| 2 | Consultar se o post ainda existe. | O estado coincide com o resultado esperado. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | GET | Rejeitar método; manter post |
| V02 | POST confirmado | Aceitar exclusão; remover post |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#posts).

### TC-S1-US31108-CA32404 — Impedir exclusão do post de outro autor

**Objetivo:** Impedir exclusão do post de outro autor.

**Origem:** CA #32404. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `social:delete_post`; métodos `GET/POST`.

**Pré-condições e dados:** Clara autenticada; post criado pela ONG Casa Amiga. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Tentar excluir diretamente o post da ONG por POST. | A autorização é recusada. |
| 2 | Consultar o post no feed e na persistência. | O post de outro autor permanece inalterado. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#posts).

## Complementos da revisão de 21/10/2026

### TC-S1-US31108-exclusao-propria — Excluir post próprio e retornar ao feed

**Objetivo:** Excluir post próprio e retornar ao feed.

**Origem:** CAs #32400, #32403, #32405. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `social:delete_post`; métodos `GET/POST`.

**Pré-condições e dados:** Clara autenticada e autora do post Ação solidária. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar a exclusão do próprio post e confirmar. | A exclusão é concluída e o usuário retorna ao feed. |
| 2 | Recarregar o feed e consultar a persistência do post. | O post foi removido definitivamente e não reaparece. |

**Regra/limite:**  Cobertura consolidada de critérios com o mesmo procedimento, sem duplicar métodos de teste.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#posts).
