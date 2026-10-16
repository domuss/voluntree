# Sprint 1 — Feature #30951: Cadastro de Post

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #31102 — Cadastro de Post

**Fonte:** Version `Sprint 1`; status `Closed`; prioridade `Normal`.

**Descrição da US:** DADO que o usuário esteja autenticado QUANDO preencher o formulário com título e conteúdo válidos e confirmar o cadastro ENTÃO o sistema deve criar o post vinculado ao autor, registrar a data automaticamente, impedir conteúdo vazio e exibi-lo no feed.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32147 | [back] Criar modelo de Post (autor, conteúdo, data de criação) | Sprint 1 |
| #32148 | [back] Registrar Post no admin do Django | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32123 — CA01 - Deve ser possível cadastrar um post por uma view | — | Sprint 1 | Especificado abaixo |
| #32124 — CA02 - Todo post deve estar vinculado a um autor | — | Sprint 1 | Especificado abaixo |
| #32125 — CA03 - Não deve ser possível salvar post com conteúdo vazio | — | Sprint 1 | Especificado abaixo |
| #32126 — CA04 - A data de criação deve ser preenchida automaticamente | — | Sprint 1 | Especificado abaixo |


### TC-S1-US31102-CA32123 — Cadastrar post pela interface do feed

**Objetivo:** Cadastrar post pela interface do feed.

**Origem:** CA #32123. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Voluntária Clara autenticada; título Ação solidária e conteúdo Encontro na praça. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o feed, preencher título e conteúdo e enviar. | O cadastro é aceito. |
| 2 | Reabrir o feed e consultar o post criado. | O post está persistido e visível com o conteúdo informado. |

### TC-S1-US31102-CA32124 — Vincular o post ao autor autenticado

**Objetivo:** Vincular o post ao autor autenticado.

**Origem:** CA #32124. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; conta de outra organização existente. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Publicar Ação solidária com conteúdo Encontro na praça. | Um novo post é criado. |
| 2 | Consultar a autoria do post. | O autor é Clara, que realizou a publicação. |

### SPEC-S1-US31102-CA32125 — Rejeitar post sem conteúdo

**Objetivo:** Rejeitar post sem conteúdo.

**Origem:** CA #32125. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; título preenchido com Ação solidária. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Tentar publicar com o conteúdo da variação. | O formulário rejeita a publicação. |
| 2 | Consultar o feed e a persistência. | Nenhum post foi criado pela tentativa inválida. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Conteúdo = vazio | Publicação rejeitada |
| V02 | Conteúdo = três espaços | Publicação rejeitada |

### TC-S1-US31102-CA32126 — Registrar automaticamente a data do post

**Objetivo:** Registrar automaticamente a data do post.

**Origem:** CA #32126. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada; relógio do ambiente conhecido. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Registrar o horário inicial e publicar um post válido sem informar data. | O post é cadastrado. |
| 2 | Registrar o horário final e consultar a data do post. | A data é preenchida automaticamente entre os dois instantes registrados. |
