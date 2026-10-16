# Sprint 2 — Feature #32616: Credenciamento do evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Relatórios](../../tests-results/README.md)

**Classificação:** especificação funcional de aceitação. Os testes automatizados existentes estão documentados separadamente como testes unitários em [inventário](../testes-unitarios.md).

## US #32622 — Credenciamento de voluntário a partir do QRCode

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Low`.

**Descrição da US:** DADO organização criou um evento com credenciamento ativado QUANDO for o dia do evento ENTÃO sistema deve permitir que organização credencie os voluntários a partir de um QRCode, confirmando os dados do voluntário e resultando na confirmação no banco de dados de que o voluntário esteve presente no evento

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32677 | [front] Adicionar aba de credenciamento para organização | Sprint 2 |
| #33373 | [back] Adicionar lógica de credenciamento de voluntário | Sprint 2 |
| #33374 | [back] Adicionar flag de credenciado na inscrição em evento do voluntário | Sprint 2 |
| #33375 | [back] Adicionar flag de credenciamento no evento | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32619 — CA02 - Organização deve conseguir credenciar voluntários a partir do QRCode | O sistema deve abrir a camêra do usuário, ler a ur, redirecionar para a página de credenciamento e confirmar o credenciamento com o credenciador, mostrando informações dos usuários. | Sprint 2 | Especificado abaixo |
| #32620 — CA03 - Sistema deve permitir que evento seja cadastrado com credenciamento sendo opcional | — | Sprint 2 | Especificado abaixo |


### TC-S2-US32622-CA32619 — Credenciar voluntário pela leitura do QRCode

**Objetivo:** Credenciar voluntário pela leitura do QRCode.

**Origem:** CA #32619. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Dia do evento; Casa Amiga organizadora autenticada; Mutirão com credenciamento ativado; Clara inscrita e ainda sem presença; câmera autorizada; QRCode de Clara disponível. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o leitor e escanear o QRCode de Clara. | A câmera lê o código e abre a página de credenciamento com os dados da voluntária. |
| 2 | Conferir os dados e confirmar o credenciamento. | A presença de Clara em Mutirão é registrada e confirmada ao credenciador. |
| 3 | Consultar a lista de credenciados. | Clara consta como credenciada no evento correto. |

### SPEC-S2-US32622-CA32620 — Cadastrar evento com credenciamento opcional

**Objetivo:** Cadastrar evento com credenciamento opcional.

**Origem:** CA #32620. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG autenticada; dados válidos de eventos com títulos distintos. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Cadastrar o evento com a opção da variação. | O cadastro é aceito. |
| 2 | Reabrir o evento e consultar a configuração. | A opção de credenciamento permanece conforme escolhida. |

Executar o mesmo procedimento com cada variação, restaurando os dados iniciais entre execuções.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Credenciamento ativado | Configuração ativa |
| V02 | Credenciamento desativado | Configuração inativa |
## US #32680 — Geração do QRCode de credenciamento

**Fonte:** Version `Sprint 2`; status `Closed`; prioridade `Low`.

**Descrição da US:** DADO que voluntário se inscreveu em evento com credenciamento ativado QUANDO selecionar a opção de gerar QRCode na página do evento ENTÃO sistema deve exibir QRCode e enviar o mesmo para o e-mail do usuário

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32678 | [front] Adicionar aba de credenciamento para voluntário | Sprint 2 |
| #32679 | [back] Adicionar lógica de geração de QRCode | Sprint 2 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32618 — CA01 - Voluntário deve conseguir gerar QRCode de credenciamento | — | Sprint 2 | Especificado abaixo |
| #32621 — CA04 - Sistema deve mostrar que o voluntário referenciado realmente foi credenciado no evento | Na entidade de inscrição deve haver um booleano de confirmação de presença do voluntário. | Sprint 2 | Especificado abaixo |


### TC-S2-US32680-CA32618 — Gerar QRCode da inscrição para credenciamento

**Objetivo:** Gerar QRCode da inscrição para credenciamento.

**Origem:** CA #32618. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara autenticada e inscrita em Mutirão com credenciamento ativado. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Gerar QRCode na página do evento. | Um QRCode é apresentado. |
| 2 | Ler o QRCode em dispositivo de teste. | O conteúdo identifica a inscrição de Clara no evento correto. |

**Observação:** A US 32680 também exige envio por e-mail; esse comportamento possui caso complementar derivado da US.

### TC-S2-US32680-CA32621 — Mostrar confirmação de presença na inscrição

**Objetivo:** Mostrar confirmação de presença na inscrição.

**Origem:** CA #32621. **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** ONG organizadora autenticada; Clara inscrita em evento com credenciamento ativo, inicialmente sem presença. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar a inscrição antes do credenciamento. | A presença é indicada como ainda não confirmada. |
| 2 | Credenciar Clara e consultar novamente inscrição e lista. | A inscrição indica presença confirmada e a interface mostra a confirmação. |

**Observação:** A fonte pede booleano na inscrição. O código atual deriva showed_up de showed_up_at; validar o comportamento e registrar separadamente a decisão sobre representação do dado.

### TC-S2-US32680-email — Enviar QRCode por e-mail

**Objetivo:** Enviar QRCode por e-mail.

**Origem:** US/tarefa (sem CA formal). **Tipo:** funcional de aceitação; execução manual planejada. **Estado inicial:** Não executado.

**Pré-condições e dados:** Clara inscrita em evento com credenciamento ativado; caixa de e-mail de teste observável. D é o dia da execução no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar geração do QRCode. | O QRCode é exibido e o envio de e-mail é solicitado. |
| 2 | Consultar a caixa de saída do ambiente. | O e-mail de Clara recebe o QRCode correspondente à sua inscrição. |

**Observação:** Requisito explícito na descrição da US 32680, embora ausente do texto do CA 32618. No backend de console, guardar a saída de e-mail como evidência.
