# Sprint 3 — Feature #30667: Acesso ao sistema pelo Google

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#arthur-araújo)

**Classificação:** especificação funcional de aceitação. **Responsável:** Arthur Araújo. **Fonte:** export do OpenProject de 30/11/2026, pp. 4–5, 8–11 e 14.

A atribuição de Arthur consta nas tarefas do pacote.

## US #31139 — Acesso ao sistema pelo Google

**Estado no OpenProject:** `New`; tarefas em `New`. **Tarefas:** #34815, #34820–#34825.

### SPEC-S3-US31139-configuracao — Configurar e iniciar o login pelo Google

**Objetivo:** Configurar e iniciar o login pelo Google.

**Origem:** US #31139 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `user:login` (GET/POST), `google_login` (POST), `google_callback` (GET) e `socialaccount_connections`.

**Pré-condições e dados:** identidade Google nova, identidade conhecida, usuário com e-mail coincidente, uma conta inativa, autorização negada e callback com estado inválido. Usar o provedor simulado para os testes HTTP.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Carregar a configuração da variação. Abrir o login e iniciar OAuth quando o provedor estiver disponível. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Google habilitado | Exibir o botão e iniciar a autorização com parâmetros do callback e PKCE. |
| V02 | Google desabilitado | Ocultar o botão e recusar o acesso direto às rotas. |
| V03 | Google habilitado sem o par de credenciais | Informar configuração incompleta. |

**Automação:** Funcional HTTP, Teste de componente. **Prontidão:** Pronto para execução.

### SPEC-S3-US31139-login-vinculo — Autenticar e vincular a identidade Google

**Objetivo:** Autenticar e vincular a identidade Google.

**Origem:** US #31139 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `user:login` (GET/POST), `google_login` (POST), `google_callback` (GET) e `socialaccount_connections`.

**Pré-condições e dados:** identidade Google nova, identidade conhecida, usuário com e-mail coincidente, uma conta inativa, autorização negada e callback com estado inválido. Usar o provedor simulado para os testes HTTP.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Iniciar OAuth por login ou conexão conforme a variação, processar o callback simulado e consultar a sessão e as identidades gravadas. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Identidade nova | Solicitar os dados locais e gravar a identidade no perfil correto. |
| V02 | Identidade já conhecida | Autenticar na conta existente e preservar seu perfil. |
| V03 | Vínculo solicitado pela sessão autenticada | Exigir reautenticação e preservar o tipo da conta. |
| V04 | E-mail coincidente ou identidade vinculada a outra conta | Recusar associação indevida e preservar o vínculo anterior. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US31139-falhas — Recusar login ou vínculo em caso de falha

**Objetivo:** Recusar login ou vínculo em caso de falha.

**Origem:** US #31139 e tarefas do pacote. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `user:login` (GET/POST), `google_login` (POST), `google_callback` (GET) e `socialaccount_connections`.

**Pré-condições e dados:** identidade Google nova, identidade conhecida, usuário com e-mail coincidente, uma conta inativa, autorização negada e callback com estado inválido. Usar o provedor simulado para os testes HTTP.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar o callback simulado com a condição da variação e conferir sessão e vínculos persistidos. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Conta inativa | Recusar login sem abrir sessão. |
| V02 | Autorização cancelada ou estado inválido | Informar erro e preservar usuários e vínculos. |
| V03 | Falha simulada do provedor | Tratar a falha sem abrir sessão nem gravar vínculo. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
