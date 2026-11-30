# Sprint 3 — Feature #30998: Listagem de inscrições

[Plano da sprint](README.md) · [Convenções e dados](../README.md#dados-de-teste)

**Classificação:** especificação funcional de aceitação. **Estado da melhoria no OpenProject:** `Confirmed`. [Melhoria #33377 no OpenProject](https://200.129.79.50:8104/projects/voluntree/work_packages/33377/activity).

## Melhoria #33377 — QR Code na listagem de inscrições

### US #35085 — Acessar o QR Code da inscrição pela listagem

Como usuário autorizado à inscrição, quero abrir seu QR Code pela listagem para acessá-lo com facilidade. **Estado da US no OpenProject:** `New`. [US #35085](https://200.129.79.50:8104/projects/voluntree/work_packages/35085/activity).

| Tarefa | Descrição | Estado no OpenProject |
| --- | --- | --- |
| [#35092](https://200.129.79.50:8104/projects/voluntree/work_packages/35092/activity) | Disponibilizar o QR Code com autorização e testes de correspondência e acesso | `New` |
| [#35093](https://200.129.79.50:8104/projects/voluntree/work_packages/35093/activity) | Adicionar o botão à listagem, tratar falhas e testar o fluxo | `New` |

Os cenários vêm das descrições da melhoria #33377 e da US #35085. `QR-01` a `QR-03` são identificadores locais da especificação.

| ID local | Cenário nas descrições do OpenProject | Caso de teste |
| --- | --- | --- |
| QR-01 | Exibir o código da inscrição selecionada | [Correspondência](#tc-s3-us35085-qr01--abrir-o-código-da-inscrição-selecionada) |
| QR-02 | Recusar acesso sem autorização, inclusive por URL direta | [Autorização](#spec-s3-us35085-qr02--recusar-acesso-sem-permissão) |
| QR-03 | Informar uma falha de carregamento sem apresentar outro código | [Indisponibilidade](#spec-s3-us35085-qr03--informar-indisponibilidade-do-código) |

## Casos de teste

### TC-S3-US35085-QR01 — Abrir o código da inscrição selecionada

**Objetivo:** Distinguir duas inscrições da mesma voluntária.

**Origem:** QR-01. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#volunteer--qr-code-na-listagem-de-inscrições).

**Contrato HTTP:** `volunteer:mySubscriptions` e `volunteer:qrcode`; método `GET`.

**Pré-condições e dados:** Clara autenticada e inscrita em dois eventos com credenciamento habilitado, ambos sem cancelamento.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Minhas inscrições e identificar o botão de QR Code de cada evento. | Cada inscrição oferece acesso ao QR Code do próprio evento. |
| 2 | Abrir cada destino, separadamente. | A página identifica o evento selecionado e fornece o link de credenciamento da inscrição correta. |
| 3 | No navegador, aguardar a geração em cada página. | Cada página exibe um QR Code para o destino de sua inscrição. |

**Automação:** Funcional HTTP e navegador. **Prontidão:** Pronto para execução.

### SPEC-S3-US35085-QR02 — Recusar acesso sem permissão

**Objetivo:** Proteger o QR Code e os dados da inscrição.

**Origem:** QR-02. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#volunteer--qr-code-na-listagem-de-inscrições).

**Contrato HTTP:** `volunteer:mySubscriptions` e `volunteer:qrcode`; método `GET`.

**Pré-condições e dados:** Clara é a única inscrita no evento com credenciamento habilitado. Guardar a URL do QR Code e repetir o acesso com os perfis da tabela.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Quando aplicável, consultar Minhas inscrições com o perfil da variação e tentar abrir a URL direta do QR Code de Clara. | O acesso segue a resposta esperada para o perfil. |

| Variação | Perfil | Resultado esperado |
| --- | --- | --- |
| V01 | João, voluntário sem a inscrição | A listagem de João não oferece o link de Clara. A URL direta retorna 404, sem o título do evento ou o destino de credenciamento. |
| V02 | Casa Amiga, perfil de organização | A URL direta retorna 403. |
| V03 | Pessoa sem sessão | A URL direta redireciona para autenticação. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US35085-QR03 — Informar indisponibilidade do código

**Objetivo:** Apresentar um erro quando o QR Code da inscrição não pode ser carregado.

**Origem:** QR-03. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#volunteer--qr-code-na-listagem-de-inscrições).

**Contrato HTTP:** `volunteer:mySubscriptions` e `volunteer:qrcode`; método `GET`. A falha da biblioteca é verificada no navegador.

**Pré-condições e dados:** Clara autenticada com inscrição elegível. Abrir Minhas inscrições e guardar seu link. Para V03, manter outra inscrição elegível da mesma voluntária.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Aplicar a condição da variação e abrir o link guardado. | A página informa a indisponibilidade de acordo com a condição. |

| Variação | Condição | Resultado esperado |
| --- | --- | --- |
| V01 | Desabilitar o credenciamento no evento | O botão some da listagem. A URL antiga responde 404 com mensagem de falha e sem código. |
| V02 | Cancelar o evento | O botão some da listagem. A URL antiga responde 404 com mensagem de falha e sem código. |
| V03 | Remover a inscrição após abrir a listagem | A URL antiga responde 404 com mensagem de falha e sem código ou título do outro evento. |
| V04 | Bloquear o carregamento da biblioteca geradora no navegador | A página informa a falha, mantém a área do código vazia e permite gerar novamente. |

**Automação:** Funcional HTTP (V01–V03) e navegador (V04). **Prontidão:** Pronto para execução.
