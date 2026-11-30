# Sprint 3 — Feature #34974: Permitir que voluntários marquem interesse em eventos

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#mariana-sarinho)

**Classificação:** especificação funcional de aceitação. **Responsável:** Mariana Sarinho. **Fonte:** export do OpenProject de 30/11/2026, pp. 2 e 11–12.

## US #34978 — Marcar e remover interesse nos detalhes do evento

**Estado no OpenProject:** `New`; tarefas em `Closed` e CAs em `New`. **Tarefas:** #34982, #34983, #34985, #34986.

### TC-S3-US34978-CA34996 — Marcar interesse e atualizar os detalhes e a lista pessoal

**Objetivo:** Marcar interesse e atualizar os detalhes e a lista pessoal.

**Origem:** CA #34996. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Nos detalhes, marcar interesse e abrir Meus interesses. | O botão mostra Interesse marcado e o evento aparece na lista. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US34978-CA34998 — Remover interesse e restaurar o estado original

**Objetivo:** Remover interesse e restaurar o estado original.

**Origem:** CA #34998. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Remover interesse e voltar aos detalhes. | O evento some da lista e volta a aparecer Tenho interesse nos detalhes. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US34978-CA34999 — Preservar interesses após encerrar a sessão

**Objetivo:** Preservar interesses após encerrar a sessão.

**Origem:** CA #34999. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Marcar, encerrar a sessão e entrar novamente. | O interesse permanece salvo e acessível. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34978-CA35000 — Impedir interesses duplicados

**Objetivo:** Impedir interesses duplicados.

**Origem:** CA #35000. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Repetir a marcação no endpoint ou a inserção direta no modelo. Consultar a quantidade de vínculos. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Marcar duas vezes pelo endpoint | Manter um único vínculo para o par voluntário/evento. |
| V02 | Inserir novamente o mesmo voluntário e evento | Rejeitar duplicidade na persistência. |

**Automação:** Funcional HTTP, Teste de componente. **Prontidão:** Pronto para execução.

### SPEC-S3-US34978-CA35002 — Manter interesses independentes de inscrição e vagas

**Objetivo:** Manter interesses independentes de inscrição e vagas.

**Origem:** CA #35002. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Marcar ou remover o interesse no evento da variação e comparar a inscrição e a quantidade de vagas após cada ação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Marcar antes da inscrição, inscrever-se, remover interesse e desistir | Manter independência entre interesse, inscrição e vagas. |
| V02 | Evento lotado | Permitir interesse sem criar inscrição ou reservar vaga. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34978-CA35004 — Restringir a marcação ao voluntário autenticado

**Objetivo:** Restringir a marcação ao voluntário autenticado.

**Origem:** CA #35004. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Com a sessão da variação, tentar marcar um evento e abrir Meus interesses. Conferir se o vínculo foi criado. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Sem sessão ou com conta sem perfil voluntário | Recusar marcação e consulta sem criar vínculo. |
| V02 | Voluntário autenticado | Permitir ação e consulta da própria lista. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

## US #34990 — Consultar meus eventos de interesse

**Estado no OpenProject:** `New`; tarefas em `Closed` e CAs em `New`; CA compartilhado #34998. **Tarefas:** #34992, #34994, #34995.

### SPEC-S3-US34990-CA35001 — Isolar a consulta e a alteração à própria sessão

**Objetivo:** Isolar a consulta e a alteração à própria sessão.

**Origem:** CA #35001. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Autenticar a sessão e consultar Meus interesses ou enviar a alteração da variação. Conferir os vínculos das duas contas. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Outra conta interessada no mesmo evento | Manter a lista restrita ao titular da sessão. |
| V02 | Enviar identificador de outro voluntário na alteração | Aplicar somente à sessão corrente e preservar o vínculo alheio. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34990-CA35003 — Abrir Meus interesses pelo menu e acessar os detalhes

**Objetivo:** Abrir Meus interesses pelo menu e acessar os detalhes.

**Origem:** CA #35003. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#mariana-sarinho).

**Contrato HTTP:** `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

**Pré-condições e dados:** dois voluntários, uma conta sem perfil de voluntário, evento com vagas e evento lotado. Para a lista, preparar estado vazio e mais de dez interesses para uma das contas. Usar `volunteer:set_interest` (POST), `volunteer:my_interests` e `event:event_details` (GET).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Meus interesses e conferir menu, links, páginas ou estado vazio conforme a variação. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Menu, página preenchida e link dos detalhes | Oferecer acesso à lista, paginar e vincular o evento aos detalhes. |
| V02 | Lista vazia após remoção | Informar que ainda não existem interesses. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
