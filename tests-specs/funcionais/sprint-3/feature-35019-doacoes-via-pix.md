# Sprint 3 — Feature #35019: Doações via Pix para ONGs

[Plano da sprint](README.md) · [Convenções e dados](../README.md#dados-de-teste)

**Classificação:** especificação funcional de aceitação. **Estado da feature no OpenProject:** `New`. [Feature #35019 no OpenProject](https://200.129.79.50:8104/projects/voluntree/work_packages/35019/activity).

## US #35020 — Gerenciar os dados Pix da minha ONG

Como ONG responsável pelo meu perfil, quero cadastrar, editar e remover minha chave Pix e o nome do beneficiário para divulgar opcionalmente uma forma de receber doações. [US #35020](https://200.129.79.50:8104/projects/voluntree/work_packages/35020/activity).

| Tarefa | Descrição | Estado no OpenProject |
| --- | --- | --- |
| [#35023](https://200.129.79.50:8104/projects/voluntree/work_packages/35023/activity) | Persistir chave Pix e beneficiário, com uma configuração opcional por ONG e migração | `Closed` |
| [#35024](https://200.129.79.50:8104/projects/voluntree/work_packages/35024/activity) | Implementar cadastro, edição e remoção com autorização da própria ONG | `Closed` |
| [#35025](https://200.129.79.50:8104/projects/voluntree/work_packages/35025/activity) | Criar área de gestão Pix da ONG | `Closed` |
| [#35026](https://200.129.79.50:8104/projects/voluntree/work_packages/35026/activity) | Testar persistência, unicidade, remoção e autorização | `Closed` |

## US #35021 — Consultar e copiar os dados Pix para doar à ONG

Como pessoa interessada em apoiar uma ONG, quero consultar e copiar os dados Pix divulgados no perfil para realizar a transferência no aplicativo do meu banco. [US #35021](https://200.129.79.50:8104/projects/voluntree/work_packages/35021/activity).

| Tarefa | Descrição | Estado no OpenProject |
| --- | --- | --- |
| [#35027](https://200.129.79.50:8104/projects/voluntree/work_packages/35027/activity) | Disponibilizar os dados atuais quando chave e beneficiário estiverem preenchidos | `Closed` |
| [#35028](https://200.129.79.50:8104/projects/voluntree/work_packages/35028/activity) | Criar Doar, área de dados, Copiar chave e orientações de transferência | `Closed` |
| [#35029](https://200.129.79.50:8104/projects/voluntree/work_packages/35029/activity) | Testar visibilidade, atualização, cópia exata e ocultação após remoção | `Closed` |

| Critério de aceitação original | US associada | Cenário |
| --- | --- | --- |
| [#35030 — CA01](https://200.129.79.50:8104/projects/voluntree/work_packages/35030/activity) — Persistir dados após novo acesso | #35020 | [Persistência](#tc-s3-us35020-ca35030--persistir-dados-entre-acessos) |
| [#35032 — CA02](https://200.129.79.50:8104/projects/voluntree/work_packages/35032/activity) — Exibir Doar com os dois campos preenchidos | #35021 | [Visibilidade](#spec-s3-us35021-ca35032--exibir-doar-com-dados-completos) |
| [#35033 — CA03](https://200.129.79.50:8104/projects/voluntree/work_packages/35033/activity) — Exibir os dados cadastrados pela ONG | #35021 | [Consulta](#tc-s3-us35021-ca35033--consultar-dados-cadastrados) |
| [#35034 — CA04](https://200.129.79.50:8104/projects/voluntree/work_packages/35034/activity) — Copiar a chave exata e informar o resultado | #35021 | [Cópia](#spec-s3-us35021-ca35034--copiar-a-chave-pix) |
| [#35035 — CA05](https://200.129.79.50:8104/projects/voluntree/work_packages/35035/activity) — Refletir alterações na área de doação | #35020 e #35021 | [Atualização](#tc-s3-us35020-ca35035--refletir-alterações-na-área-de-doação) |
| [#35036 — CA06](https://200.129.79.50:8104/projects/voluntree/work_packages/35036/activity) — Ocultar Doar após remoção | #35020 e #35021 | [Remoção](#tc-s3-us35020-ca35036--remover-dados-e-ocultar-doar) |
| [#35038 — CA07](https://200.129.79.50:8104/projects/voluntree/work_packages/35038/activity) — Impedir alterações por outra ONG | #35020 | [Autorização](#spec-s3-us35020-ca35038--proteger-a-gestão-pix) |
| [#35039 — CA08](https://200.129.79.50:8104/projects/voluntree/work_packages/35039/activity) — Orientar a transferência e a conferência do beneficiário | #35021 | [Orientações](#tc-s3-us35021-ca35039--orientar-a-transferência) |

## Casos de teste

Usar Casa Amiga como ONG titular, uma segunda ONG e Clara como doadora autenticada. A gestão usa `user:manage_pix` (GET/POST) e `user:remove_pix` (POST). A consulta usa `user:profile` (GET), com `?doar=1` ao acionar **Doar**. Restaurar o estado inicial antes de cada variação.

### TC-S3-US35020-CA35030 — Persistir dados entre acessos

**Objetivo:** Recuperar os dados salvos após encerrar e iniciar uma sessão.

**Origem:** CA #35030. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:manage_pix` (`GET/POST`), `user:logout` (`POST`) e `user:login` (`GET/POST`).

**Pré-condições e dados:** Casa Amiga autenticada, sem configuração Pix. Chave `+5583987654321` com dois espaços em cada extremidade e beneficiário `Associação Casa Amiga`.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir Gerenciar dados Pix, informar chave e beneficiário e salvar. | O perfil abre após o envio e a configuração fica associada à Casa Amiga. |
| 2 | Sair, entrar novamente e reabrir Gerenciar dados Pix. | O formulário apresenta os mesmos valores, disponíveis para edição. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US35021-CA35032 — Exibir Doar com dados completos

**Objetivo:** Condicionar a divulgação ao preenchimento dos dois campos.

**Origem:** CA #35032. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:profile`; método `GET`.

**Pré-condições e dados:** Clara autenticada. Preparar a configuração de Casa Amiga segundo a variação. Inserir os estados incompletos na fixture para testar a exibição independentemente do formulário.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o perfil da Casa Amiga. Nos estados incompletos, consultar também o link direto da área de doação. | A opção Doar e a área de dados seguem o resultado da variação. |

| Variação | Estado inicial | Resultado esperado |
| --- | --- | --- |
| V01 | Chave e beneficiário preenchidos | O perfil oferece Doar. A área de dados abre ao acionar a opção. |
| V02 | ONG sem configuração | Doar fica oculto. |
| V03 | Chave vazia ou apenas com espaços | Doar fica oculto e o link direto mantém a área de dados oculta. |
| V04 | Beneficiário vazio | Doar fica oculto e o link direto mantém a área de dados oculta. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US35021-CA35033 — Consultar dados cadastrados

**Objetivo:** Exibir a chave e o beneficiário da ONG consultada.

**Origem:** CA #35033. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:profile`; método `GET` com `?doar=1`.

**Pré-condições e dados:** Casa Amiga com chave `+5583987654321` cadastrada com dois espaços em cada extremidade e beneficiário `Associação Casa Amiga`. Clara autenticada.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o perfil da Casa Amiga e acessar o destino de Doar. | A área apresenta a chave e o beneficiário cadastrados. O valor disponibilizado para cópia preserva inclusive os espaços. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US35021-CA35034 — Copiar a chave Pix

**Objetivo:** Confirmar a cópia somente após sucesso e informar uma falha de cópia.

**Origem:** CA #35034. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:profile`; método `GET` com `?doar=1`. A cópia usa JavaScript no navegador.

**Pré-condições e dados:** área de doação aberta, chave `Doacoes+Pix@EXAMPLE.com` com dois espaços em cada extremidade. Controlar a resposta da Clipboard API para cada variação.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Acionar Copiar chave. | O navegador recebe a chave inteira, incluindo espaços e maiúsculas. |
| 2 | Aguardar o resultado da cópia. | O estado da operação e a mensagem correspondem à variação. |

| Variação | Resposta da Clipboard API | Resultado esperado |
| --- | --- | --- |
| V01 | Sucesso | A confirmação aparece após a conclusão da operação. |
| V02 | Rejeição | A interface informa a falha e mantém a chave disponível para seleção manual. |

**Automação:** Funcional navegador. **Prontidão:** Pronto para execução.

### TC-S3-US35020-CA35035 — Refletir alterações na área de doação

**Objetivo:** Publicar os valores recém-salvos.

**Origem:** CA #35035, associado às US #35020 e #35021. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:manage_pix` (`GET/POST`) e `user:profile` (`GET`).

**Pré-condições e dados:** Casa Amiga já divulga dados Pix. Usar a nova chave `Doacoes+Pix@EXAMPLE.com` e o nome `Novo beneficiário`.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Como Casa Amiga, editar os dois campos e salvar. | A configuração da ONG é atualizada e ela continua com um único registro Pix. |
| 2 | Como Clara, reabrir a área de doação. | A chave disponibilizada para cópia e o beneficiário refletem os valores novos. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US35020-CA35036 — Remover dados e ocultar Doar

**Objetivo:** Encerrar a divulgação da chave removida.

**Origem:** CA #35036, associado às US #35020 e #35021. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:manage_pix` (`GET`), `user:remove_pix` (`POST`) e `user:profile` (`GET`).

**Pré-condições e dados:** Casa Amiga divulga dados Pix. Guardar o link da área de doação.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Como Casa Amiga, abrir a gestão e enviar a remoção. | O perfil abre após o envio e o registro Pix da ONG é removido. |
| 2 | Como Clara, abrir o link de doação guardado. | O perfil oculta Doar, a área de doação e a chave anterior. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US35020-CA35038 — Proteger a gestão Pix

**Objetivo:** Impedir que outra ONG altere os dados da titular.

**Origem:** CA #35038. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:manage_pix` (`GET/POST`) e `user:remove_pix` (`POST`).

**Pré-condições e dados:** autenticar a segunda ONG. Usar o identificador do perfil de Casa Amiga nas requisições diretas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Solicitar a abertura do formulário ou enviar a operação da variação para o perfil de Casa Amiga. | A resposta é 403 e o estado do registro segue o resultado da variação. |

| Variação | Operação | Resultado esperado |
| --- | --- | --- |
| V01 | Abrir o formulário e tentar cadastrar em perfil sem Pix | O formulário fica inacessível e nenhum registro é criado. |
| V02 | Enviar uma edição com outra chave em perfil com Pix | Chave e beneficiário originais são preservados. |
| V03 | Enviar a remoção para perfil com Pix | A configuração original permanece cadastrada. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### TC-S3-US35021-CA35039 — Orientar a transferência

**Objetivo:** Apresentar as instruções e os limites do Voluntree na doação.

**Origem:** CA #35039. **Classificação:** funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#user--doações-via-pix).

**Contrato HTTP:** `user:profile`; método `GET` com `?doar=1`.

**Pré-condições e dados:** Clara autenticada e com a área de doação de Casa Amiga aberta.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Consultar as orientações ao lado da chave e do beneficiário. | A página orienta a escolher o valor, transferir no aplicativo do banco e conferir o beneficiário. A página informa que o Voluntree não verifica automaticamente a titularidade da chave nem confirma o recebimento. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
