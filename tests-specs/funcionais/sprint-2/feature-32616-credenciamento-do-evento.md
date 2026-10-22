# Sprint 2 — Feature #32616: Credenciamento do evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md)

**Classificação:** especificação funcional de aceitação.

## US #32622 — Credenciamento de voluntário a partir do QRCode

**Fonte:** Version `Sprint 2`; status `Closed`.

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

**Origem:** CA #32619. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:check_in / event:checked_in`; métodos `GET/POST`.

**Pré-condições e dados:** Evento com credenciamento ativo; relógio dentro de [início, término); Casa Amiga organizadora autenticada; Clara inscrita e sem presença; câmera simulada com QRCode válido. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o leitor e escanear o QRCode de Clara. | A câmera lê o código e abre a página de credenciamento com os dados da voluntária. |
| 2 | Conferir os dados e confirmar o credenciamento. | A presença de Clara em Mutirão é registrada e confirmada ao credenciador. |
| 3 | Consultar a lista de credenciados. | Clara consta como credenciada no evento correto. |

**Regra/limite:** D15: somente dentro do intervalo, início inclusivo e término exclusivo. A câmera é simulada, mas gerador, decoder e navegação real devem executar no teste de navegador.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

### SPEC-S2-US32622-CA32620 — Cadastrar evento com credenciamento opcional

**Objetivo:** Cadastrar evento com credenciamento opcional.

**Origem:** CA #32620. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:create_event`; métodos `GET/POST`.

**Pré-condições e dados:** ONG autenticada; dados válidos de eventos com títulos distintos. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Cadastrar o evento com a opção da variação. | O cadastro é aceito. |
| 2 | Reabrir o evento e consultar a configuração. | A opção de credenciamento permanece conforme escolhida. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Credenciamento ativado | Configuração ativa |
| V02 | Credenciamento desativado | Configuração inativa |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

## US #32680 — Geração do QRCode de credenciamento

**Fonte:** Version `Sprint 2`; status `Closed`.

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

**Origem:** CA #32618. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `volunteer:qrcode_generate [contrato novo] / volunteer:qrcode`; métodos `POST/GET`.

**Pré-condições e dados:** Clara autenticada e inscrita em Mutirão com credenciamento ativado. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Gerar QRCode na página do evento. | Um QRCode é apresentado. |
| 2 | Ler o QRCode em dispositivo de teste. | O conteúdo identifica a inscrição de Clara no evento correto. |

**Regra/limite:** A US 32680 também exige envio por e-mail; esse comportamento possui caso complementar derivado da US.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#qrcode).

### TC-S2-US32680-CA32621 — Mostrar confirmação de presença na inscrição

**Objetivo:** Mostrar confirmação de presença na inscrição.

**Origem:** CA #32621. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:event_details`; métodos `GET`.

**Pré-condições e dados:** ONG organizadora autenticada; Clara inscrita em evento com credenciamento ativo, inicialmente sem presença. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar a inscrição antes do credenciamento. | A presença é indicada como ainda não confirmada. |
| 2 | Credenciar Clara e consultar novamente inscrição e lista. | A inscrição indica presença confirmada e a interface mostra a confirmação. |

**Regra/limite:** D17: sinal de presença observável é Subscription.showed_up derivado de showed_up_at. O bug #33378 também exige mostrar a confirmação ao próprio voluntário nos detalhes; não exigir um segundo booleano persistido.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

### TC-S2-US32680-email — Enviar QRCode por e-mail

**Objetivo:** Enviar QRCode por e-mail.

**Origem:** US/tarefa (sem CA formal). **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `volunteer:qrcode_generate [contrato novo] / volunteer:qrcode`; métodos `POST/GET`.

**Pré-condições e dados:** Clara inscrita em evento com credenciamento ativado; caixa de e-mail de teste observável. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Executar a ação explícita de Gerar QRCode. | Um QRCode é apresentado e exatamente um e-mail é enviado para o e-mail cadastrado de Clara. |
| 2 | Consultar a caixa de saída de teste e decodificar o anexo PNG. | O anexo contém o mesmo destino de credenciamento do QRCode exibido. |
| 3 | Consultar/recarregar a página e depois acionar Gerar novamente. | Consulta/recarga não enviam novo e-mail; Gerar novamente envia exatamente mais um e-mail. |

**Regra/limite:** D06/D16: usar backend locmem, sem envio externo. E-mail exige PNG com o mesmo código, destinatário do próprio voluntário e uma mensagem por ação explícita.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#qrcode).

## Complementos da revisão de 21/10/2026

### SPEC-S2-BUG33378-presenca-nos-detalhes — Mostrar presença ao próprio voluntário

**Objetivo:** Mostrar presença ao próprio voluntário.

**Origem:** Bug #33378. **Classificação:** funcional de aceitação / confirmação. **Execução:** Não executado.

**Contrato HTTP:** `event:event_details`; métodos `GET`.

**Pré-condições e dados:** Clara inscrita em Mutirão e autenticada; João também inscrito. Consultar como Clara. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir os detalhes no estado da variação. | A página informa o estado de credenciamento de Clara. |
| 2 | Recarregar a página e conferir o vínculo consultado. | A indicação persiste e representa a inscrição de Clara, nunca a de João. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Clara ainda sem presença | Não credenciada |
| V02 | Somente João credenciado | Clara continua não credenciada |
| V03 | Clara credenciada | Credenciamento/presença confirmado |

**Regra/limite:** Bug em Confirmed: criar teste de reprodução/aceitação, sem declarar correção confirmada antes de executar.

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

Vínculo à feature/US é analítico para organizar a confirmação; o export vincula este item somente ao épico #33363.

### SPEC-S2-US32622-janela-credenciamento — Validar período do credenciamento no servidor

**Objetivo:** Validar período do credenciamento no servidor.

**Origem:** Decisão/US/tarefa #32622. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:check_in / event:checked_in`; métodos `GET/POST`.

**Pré-condições e dados:** Evento com flag ativa; Casa Amiga organizadora; Clara inscrita sem presença; restaurar a inscrição antes de cada variação. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Fixar relógio e enviar POST de credenciamento com CSRF válido. | O resultado segue a janela da variação. |
| 2 | Consultar showed_up_at e showed_up. | Fora da janela não altera a inscrição; dentro dela registra presença no instante controlado. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | 1 segundo antes do início | 409; sem presença |
| V02 | Exatamente no início | 302; presença registrada |
| V03 | 1 segundo antes do término | 302; presença registrada |
| V04 | Exatamente no término | 409; sem presença |
| V05 | 1 segundo após término | 409; sem presença |

**Regra/limite:** D15: [início, término). Falta de autorização continua 403/404 e não deve ser confundida com impedimento temporal.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

### TC-S2-US32622-repeticao-credenciamento — Preservar primeira confirmação de presença

**Objetivo:** Preservar primeira confirmação de presença.

**Origem:** Decisão/US/tarefa #32622. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:check_in / event:checked_in`; métodos `GET/POST`.

**Pré-condições e dados:** Evento aberto para credenciamento; inscrição de Clara com showed_up_at já preenchido. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a confirmação e reenviar POST da mesma inscrição dentro da janela. | A interface informa que a pessoa já está credenciada. |
| 2 | Reconsultar a inscrição. | Não cria inscrição duplicada nem substitui o primeiro instante de presença. |

**Regra/limite:** Regressão derivada do fluxo já credenciado e da confirmação de presença; idempotência do registro.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

### SPEC-S2-US32680-autorizacao-qrcode — Autorizar consulta e geração do QRCode

**Objetivo:** Autorizar consulta e geração do QRCode.

**Origem:** Decisão/US/tarefa #32680. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `volunteer:qrcode_generate [contrato novo] / volunteer:qrcode`; métodos `POST/GET`.

**Pré-condições e dados:** Evento com Clara inscrita e credenciamento ativado, exceto quando a variação altera a condição; backend de e-mail locmem vazio. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar GET de consulta e POST explícito de geração com o ator/estado da variação. | A autorização corresponde ao resultado esperado. |
| 2 | Consultar inscrições e outbox. | Tentativa recusada não expõe código da inscrição, não altera presença e não envia e-mail. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Anônimo | 302 para login |
| V02 | Organização autenticada | 403 por perfil |
| V03 | João sem inscrição nesse evento | 404 |
| V04 | Clara inscrita; credenciamento desativado | 404 |
| V05 | Slug de evento inexistente | 404 |

**Regra/limite:** D06/D16; testar as duas operações separadamente em cada variação. Consulta válida é GET sem envio; geração explícita é POST com token CSRF.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#qrcode).

### SPEC-S2-US32622-autorizacao-credenciamento — Recusar credenciamento sem vínculo autorizado

**Objetivo:** Recusar credenciamento sem vínculo autorizado.

**Origem:** Decisão/US/tarefa #32622. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:check_in / event:checked_in`; métodos `GET/POST`.

**Pré-condições e dados:** Casa Amiga organiza Mutirão com flag ativa; Clara inscrita; relógio dentro da janela. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Enviar GET e POST de credenciamento com a condição da variação. | Acesso recusado conforme o resultado esperado. |
| 2 | Consultar a inscrição e a lista de presenças. | Nenhuma presença é registrada ou alterada. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Organização Vizinha não organizadora | 404 |
| V02 | Clara voluntária tenta credenciar | 403 |
| V03 | Voluntário existente, mas sem inscrição no evento | 404 |
| V04 | Evento com credenciamento desativado | 404 |

**Regra/limite:** O 404 deve representar recurso inacessível; DoesNotExist não tratado com resposta 500 não atende ao contrato.

**Automação:** Funcional HTTP. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

### SPEC-S2-US32622-camera-invalidos — Tratar câmera indisponível e código inválido

**Objetivo:** Tratar câmera indisponível e código inválido.

**Origem:** Decisão/US/tarefa #32622. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `event:check_in / event:checked_in`; métodos `GET/POST`.

**Pré-condições e dados:** Organizadora autorizada; evento na janela de credenciamento; navegador com câmera simulada; decoder real e assets locais fixados. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o leitor e fornecer a condição da variação. | O leitor informa o estado/erro sem navegar para destino indevido. |
| 2 | Conferir URL e presença; fechar ou tentar novamente. | Nenhuma inscrição muda; o usuário consegue sair ou repetir; fechar encerra as tracks da câmera. |

Restaurar o estado inicial antes de cada variação. Cada linha é um item de execução independente.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | getUserMedia rejeita com NotAllowedError | Informar permissão negada e oferecer nova tentativa |
| V02 | Frames sem QRCode | Continuar leitura sem redirecionar |
| V03 | QRCode com URL de domínio externo | Recusar destino e manter o fluxo no sistema |

**Regra/limite:** Isolar apenas hardware/permissão. Não substituir o decoder por retorno fabricado no caso positivo de leitura real.

**Automação:** Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#credenciamento).

### TC-S2-US32680-erro-gerador — Informar falha do gerador e permitir repetir

**Objetivo:** Informar falha do gerador e permitir repetir.

**Origem:** Decisão/US/tarefa #32680. **Classificação:** funcional de aceitação. **Execução:** Não executado.

**Contrato HTTP:** `volunteer:qrcode_generate [contrato novo] / volunteer:qrcode`; métodos `POST/GET`.

**Pré-condições e dados:** Clara inscrita; consulta autorizada do QRCode; interceptar o carregamento do asset qrcodejs para falhar. Usar as [fixtures e o relógio controlado](../README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir a página e provocar erro de carregamento do gerador. | Mensagem de falha legível; estado de carregamento encerrado; ação de repetir disponível. |
| 2 | Restaurar o asset e tentar novamente. | O código é gerado e a interface informa que está pronto; consulta isolada não gera e-mail. |

**Regra/limite:** Teste do estado de erro do componente de geração. A falha esperada do asset faz parte do caso e não pode causar aprovação por ausência de erro de execução.

**Automação:** Funcional navegador. **Prontidão:** Pronto para implementação. [Contrato](../README.md#qrcode).
