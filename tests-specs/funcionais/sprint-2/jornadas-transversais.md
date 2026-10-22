# Jornadas funcionais transversais — Sprint 2

[Plano da sprint](README.md) · [Como organizar os testes funcionais](../README.md)

Estas jornadas complementam os cenários focados das features e revalidam comportamentos da sprint 1 na sprint 2. Cada uma é um teste independente, com dados próprios; não há dependência da execução de outra jornada. A lista de features indica verificações efetivas, não apenas autenticação ou massa preparatória.

### TC-S2-JOR-01-gestao-evento — Criar, localizar e alterar um evento

**Objetivo:** Criar, localizar e alterar um evento.

**Origem:** US #32210 e CAs 32130,32211,32216,31604,31204,32673. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30577, #30579, #30540, #30582, #32224, #30538. **US:** #32113, #32210, #31133, #31124, #31135, #32225, #31125.

**Contrato HTTP:** `event:create_event / event:list_my_events / event:event_details / event:edit_event / event:list_events`; métodos `GET/POST`.

**Pré-condições e dados:** CASA autenticada em contexto próprio; evento Campanha somente de VIZINHA como controle; nenhum evento com título Jornada Horizonte; dados válidos de evento futuro. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Criar Jornada Horizonte com descrição inicial e Salvar e sair. | O evento é salvo uma vez, CASA associada automaticamente e destino Meus eventos. |
| 2 | Conferir Meus eventos e abrir os detalhes do evento recém-criado. | O evento está listado; Campanha de VIZINHA não está; detalhes mostram título, descrição, data/hora, local e vagas informados. |
| 3 | Abrir Alterar, mudar título para Jornada Horizonte Atualizada e descrição para Projeto Azul; Salvar e sair. | O mesmo evento mantém o PK, recebe os novos valores e abre seus detalhes com slug atualizado. |
| 4 | Buscar Projeto Azul pelo campo do layout e abrir o resultado. | A busca pela descrição encontra exatamente o evento atualizado; detalhes preservam dados e organizadora CASA. |

**Regra/limite:** Jornada da sprint 2 que revalida comportamentos da sprint 1. A autenticação é preparação, não uma feature aprovada por esta jornada.

**Automação:** Funcional navegador. [Contrato](../README.md#jornadas).

### TC-S2-JOR-02-inscricao-cancelamento — Inscrever e cancelar mantendo vagas consistentes

**Objetivo:** Inscrever e cancelar mantendo vagas consistentes.

**Origem:** US #31128 e CAs 31565,31606. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30538, #30540, #30541, #30998, #30542. **US:** #31125, #31124, #31127, #31129, #31128.

**Contrato HTTP:** `event:list_events / event:event_details / volunteer:subscribe / volunteer:mySubscriptions / volunteer:unsubscribe`; métodos `GET/POST`.

**Pré-condições e dados:** CLARA autenticada; Mutirão aberto com 2 vagas e sem inscritos; JOAO inscrito apenas em Campanha. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Na lista geral selecionar Mutirão e conferir disponibilidade. | Detalhes do evento correto mostram 2 vagas disponíveis. |
| 2 | Solicitar inscrição e cancelar a confirmação; atualizar a consulta. | Nenhuma inscrição de Clara é criada; ainda há 2 vagas. |
| 3 | Solicitar novamente e confirmar a inscrição. | Existe exatamente uma inscrição de Clara; disponibilidade passa a 1 e a ação passa a cancelamento. |
| 4 | Abrir Minhas inscrições. | Mutirão aparece; a inscrição de João em Campanha não aparece. |
| 5 | Solicitar cancelamento e primeiro desistir; repetir e confirmar. | Desistir mantém o vínculo; confirmar remove somente a inscrição de Clara. A confirmação redireciona a Minhas inscrições (D21). |
| 6 | Reabrir Minhas inscrições e detalhes do evento. | A inscrição de Clara não aparece; disponibilidade volta a 2; a inscrição de João em Campanha permanece. |

**Regra/limite:** Relaciona inscrição, cancelamento e a disponibilidade observada em outra feature. Não exige cadastro/login dentro do teste, pois estes são pré-condições.

**Automação:** Funcional navegador. [Contrato](../README.md#jornadas).

### TC-S2-JOR-03-qrcode-presenca — Do evento criado à presença confirmada pelo QRCode

**Objetivo:** Do evento criado à presença confirmada pelo QRCode.

**Origem:** US #32622 e CAs 32620,32618,32619,32621. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30577, #30541, #32616, #30540. **US:** #32210, #32113, #31127, #32680, #32622, #31124.

**Contrato HTTP:** `event:create_event / volunteer:subscribe / volunteer:qrcode_generate / volunteer:qrcode / event:check_in / event:event_details`; métodos `GET/POST`.

**Pré-condições e dados:** Contextos separados CASA e CLARA autenticados; relógio T0; caixa locmem vazia; câmera simulada com decoder real. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Como CASA, criar evento com credenciamento ativo, início T0+1h, duração 2h e vaga disponível. | Evento e flag são persistidos; CASA permanece organizadora. |
| 2 | Como CLARA, localizar o evento e confirmar inscrição. | Clara está inscrita no evento e ainda sem presença. |
| 3 | Gerar QRCode explicitamente e conferir o e-mail. | Código é exibido; exatamente um e-mail para Clara contém PNG com o mesmo destino de credenciamento. |
| 4 | Avançar relógios para T0+1h; como CASA, abrir leitor e fornecer frames com esse QRCode. | A leitura real abre a confirmação da inscrição de Clara no evento correto; presença ainda não está marcada. |
| 5 | Conferir os dados e confirmar o credenciamento. | A inscrição registra o instante controlado de presença e a lista da organização confirma o credenciamento. |
| 6 | Como CLARA, atualizar os detalhes do evento. | O próprio credenciamento aparece confirmado e corresponde à sua inscrição; não é informação de outra pessoa. |

**Regra/limite:** Valida integração entre perfis, geração/envio, câmera, registro de presença e consulta final. Abrir a URL diretamente não substitui a etapa de leitura de frames.

**Automação:** Funcional navegador. [Contrato](../README.md#jornadas).

### TC-S2-JOR-04-ciclo-social — Publicar, seguir o autor, curtir e excluir a publicação

**Objetivo:** Publicar, seguir o autor, curtir e excluir a publicação.

**Origem:** US #31102 e CAs 32123,32124,32131,32611,32614,32615,32643,32644,32646,32400,32403,32405. **Execução:** Não executado. **Prontidão:** Pronto para implementação.

**Features verificadas:** #30951, #30970, #30982, #32630, #30963. **US:** #31102, #31103, #31116, #32634, #31108.

**Contrato HTTP:** `social:feed / user:profile / user:follow / social:like_post / social:delete_post`; métodos `GET/POST`.

**Pré-condições e dados:** Contextos independentes CASA e CLARA autenticados; nenhuma relação entre as contas; feed sem o post Jornada Social. Usar [dados de teste](../README.md#dados-de-teste).

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Como CASA, publicar Jornada Social com conteúdo Ação conjunta. | O feed mostra a publicação com CASA como autora e os dados informados. |
| 2 | Como CLARA, localizar a publicação, abrir a conta CASA pelo link de autoria, seguir e voltar ao feed. | Follow(Clara, Casa) é persistido e a página da conta indica Seguindo; a publicação continua no feed geral. |
| 3 | Curtir o post e atualizar o feed. | Há exatamente uma curtida de Clara; total é 1 e seu botão está ativo. |
| 4 | Acionar novamente a curtida e atualizar. | A curtida de Clara é removida; total volta a 0 e botão fica inativo. |
| 5 | Como CASA, solicitar e confirmar a exclusão da publicação; como CLARA, atualizar o feed. | O post deixa de existir e não aparece em nenhum dos contextos; a relação entre as contas permanece. |

**Regra/limite:** Seguir e curtir são ações independentes: os testes focados também exercitam curtir sem seguir. Esta jornada não cria feed filtrado por seguimento nem consulta de quem curtiu, que não foram especificados nas fontes. O seguimento acontece na página da conta; curtir usa action=like e descurtir action=unlike.

**Automação:** Funcional navegador. [Contrato](../README.md#jornadas).
