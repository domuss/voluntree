# Testes funcionais por feature

**Execução:** 22/10/2026, America/Fortaleza, sobre `efe9a17` mais as alterações de testes desta entrega. **Fonte das features:** export "Todos abertos" do OpenProject de 22/10/2026, somado às features já fechadas das Sprints 1 e 2 descritas em [`tests-specs`](../tests-specs/README.md).

Cada feature implementada tem **um teste funcional** que percorre o fluxo principal como o usuário faria: abre as páginas, executa a ação e confere o que aparece na tela e o que ficou gravado, de acordo com os CAs da feature. Esses são os únicos testes da categoria `functional`. Eles ficam em `apps/<app>/tests/functional/test_features.py`:

```bash
.venv/bin/python manage.py test apps --tag=functional --verbosity 2
```

**Resultado:** 37 features com teste. **34 passaram e 3 falharam.** As 3 falhas são divergências da aplicação em relação aos CAs, que os testes detalhados já apontavam em 21/10. Os testes não foram ajustados para passar. Evidência: [functional.log](evidencias/2026-10-22/functional.log).

O teste por feature cobre o fluxo principal de cada feature. Os cenários detalhados das specs, com negativos, limites, permissões e variações, foram retirados da suíte em 22/10. O resultado deles na execução de 21/10 continua nos [relatórios das sprints](README.md#execução-de-21102026).

## Sprint 3 — Execução de 30/11/2026

| Feature ou melhoria | Teste do fluxo principal | O que o fluxo verifica | Resultado |
| --- | --- | --- | --- |
| #35019 — Doações via Pix para ONGs | [Gestão dos dados](../apps/user/tests/functional/test_pix.py#L27) · [Consulta pelo doador](../apps/user/tests/functional/test_pix.py#L71) | Persistência entre sessões, exibição da opção Doar, dados atuais e instruções | Passou |
| #33377 — QR Code na listagem de inscrições | [Correspondência do QR Code](../apps/volunteer/tests/functional/test_subscription_qrcode.py#L20) | O botão de cada inscrição abre o destino de credenciamento correspondente | Passou |

O [relatório da Sprint 3](sprint-3.md) registra a cobertura HTTP e de navegador por critério no commit `9940135`. As tabelas abaixo se referem à execução de 22/10.

## Rastreabilidade

### Contas, acesso e infraestrutura

| Feature | Teste | O que o fluxo verifica | Resultado |
| --- | --- | --- | --- |
| #30408 — Cadastro básico de voluntário (fechada) | [`test_feature_30408_cadastro_basico_de_voluntario`](../apps/user/tests/functional/test_features.py#L23) | Campos do formulário; conta criada com senha em hash e perfil de voluntário; sessão iniciada | Passou |
| #30410 — Cadastro básico de organização | [`test_feature_30410_cadastro_basico_de_organizacao`](../apps/user/tests/functional/test_features.py#L38) | CAs #32638–#32641: campos, CNPJ inválido informado sem gravar, cadastro válido com mensagem de sucesso | Passou |
| #30665 — Acesso ao sistema com dados pessoais básicos (fechada) | [`test_feature_30665_acesso_ao_sistema_com_dados_pessoais_basicos`](../apps/user/tests/functional/test_features.py#L57) | Senha errada recusada; login correto abre a sessão e leva aos eventos | Passou |
| #30902 — Encerramento de sessão (fechada) | [`test_feature_30902_encerramento_de_sessao`](../apps/user/tests/functional/test_features.py#L73) | CAs #32111/#32112: sair pelo menu e perder o acesso a páginas restritas | Passou |
| #30909 — Consulta de perfil de usuário (fechada) | [`test_feature_30909_consulta_de_perfil_de_usuario`](../apps/user/tests/functional/test_features.py#L86) | Admin busca e consulta a conta, sem expor a senha; usuário vê o próprio perfil | Passou |
| #30420 — Alteração dos dados do perfil (fechada) | [`test_feature_30420_alteracao_dos_dados_do_perfil`](../apps/user/tests/functional/test_features.py#L104) | CA #32188: admin altera o nome e recebe a confirmação | Passou |
| #30421 — Exclusão do perfil (fechada) | [`test_feature_30421_exclusao_do_perfil`](../apps/user/tests/functional/test_features.py#L120) | CAs #32192–#32196: desativar com confirmação, sem exclusão física, bloquear o login e reativar | Passou |
| #30982 — Inclusão de conta seguida (fechada) | [`test_feature_30982_inclusao_de_conta_seguida`](../apps/user/tests/functional/test_features.py#L142) | Seguir pelo perfil do autor aberto no feed; indicador "Seguindo"; vínculo na direção correta | Passou |
| #32199 — Proteção de rotas privadas | [`test_feature_32199_protecao_de_rotas_privadas`](../apps/core/tests/functional/test_features.py#L25) | Anônimo é levado ao login e, depois de entrar, volta à página pedida | Passou |
| #32200 — Proteção de rotas específicas (org e vol) | [`test_feature_32200_protecao_de_rotas_especificas_org_e_vol`](../apps/core/tests/functional/test_features.py#L40) | Menu e acesso conforme o perfil; outra organização recebe 404 no evento alheio | Passou |
| #31144 — Criação de projeto Django | [`test_feature_31144_criacao_de_projeto_django`](../apps/core/tests/functional/test_features.py#L16) | CA #31212: `check` sem erros, migrações em dia e página de login respondendo | Passou |

### Organização e eventos

| Feature | Teste | O que o fluxo verifica | Resultado |
| --- | --- | --- | --- |
| #30538 — Listagem dos eventos | [`test_feature_30538_listagem_dos_eventos`](../apps/organization/tests/functional/test_features.py#L33) | CAs #31563–#31565: só eventos ativos, dados do card e acesso aos detalhes | **Falhou:** o evento encerrado aparece na lista inicial (CA #31563). O card também não mostra a organização (CA #31564) |
| #30540 — Consulta dos dados de um evento específico | [`test_feature_30540_consulta_dos_dados_de_um_evento_especifico`](../apps/organization/tests/functional/test_features.py#L49) | CAs #31604–#31608: dados completos, disponibilidade, 404 para evento inexistente e retorno à listagem | Passou |
| #30577 — Cadastro de evento | [`test_feature_30577_cadastro_de_evento`](../apps/organization/tests/functional/test_features.py#L62) | CAs #32130/#32211: criar pelo formulário, organização incluída automaticamente, salvar e sair para Meus eventos | **Falhou:** "Salvar e sair" leva aos detalhes do evento, não a Meus eventos (CA #32130) |
| #30579 — Consulta dos meus eventos | [`test_feature_30579_consulta_dos_meus_eventos`](../apps/organization/tests/functional/test_features.py#L77) | CAs #32216–#32218: só os eventos da organização, dados do card e acesso aos detalhes | **Falhou:** o card não mostra a organização responsável (CA #32217) |
| #30581 — Exclusão de evento | [`test_feature_30581_exclusao_de_evento`](../apps/organization/tests/functional/test_features.py#L90) | CAs #31199/#31239: excluir a partir de Meus eventos, com confirmação e total de inscritos | Passou |
| #30582 — Alteração de evento | [`test_feature_30582_alteracao_de_evento`](../apps/organization/tests/functional/test_features.py#L107) | CAs #31204/#31245: editar a partir dos detalhes, salvar e sair, organizadora preservada | Passou |
| #32224 — Busca de evento | [`test_feature_32224_busca_de_evento`](../apps/organization/tests/functional/test_features.py#L125) | CAs #32672/#32673: campo de busca, correspondência no título e na descrição | Passou |
| #30938 — Listagem de voluntários por evento | [`test_feature_30938_listagem_de_voluntarios_por_evento`](../apps/organization/tests/functional/test_features.py#L138) | CAs #32486–#32489: só os voluntários do evento, pelo nome, e mensagem quando vazio | Passou |
| #30939 — Listagem de organizações por evento (fechada) | [`test_feature_30939_listagem_de_organizacoes_por_evento`](../apps/organization/tests/functional/test_features.py#L156) | CAs #32493–#32496: só as organizadoras do evento, pelo nome, e mensagem quando vazio | Passou |
| #32616 — Credenciamento do evento | [`test_feature_32616_credenciamento_do_evento`](../apps/organization/tests/functional/test_features.py#L172) | CAs #32618–#32621: evento com credenciamento, QRCode do voluntário, confirmação pela organização e presença registrada | Passou |

### Voluntário

| Feature | Teste | O que o fluxo verifica | Resultado |
| --- | --- | --- | --- |
| #30541 — Inscrição em um evento (fechada) | [`test_feature_30541_inscricao_em_um_evento`](../apps/volunteer/tests/functional/test_features.py#L17) | Inscrever-se pelos detalhes; vaga descontada; opção de cancelar | Passou |
| #30542 — Cancelamento de inscrição | [`test_feature_30542_cancelamento_de_inscricao`](../apps/volunteer/tests/functional/test_features.py#L32) | CAs #31570, #31571 e #31575: cancelar pela listagem, com confirmação, e voltar à listagem | Passou |
| #30998 — Listagem de inscrições | [`test_feature_30998_listagem_de_inscricoes`](../apps/volunteer/tests/functional/test_features.py#L49) | CAs #31554–#31560: só as inscrições do usuário, dados do evento, link para os detalhes e mensagem quando vazio | Passou |

### Posts, comentários e curtidas

| Feature | Teste | O que o fluxo verifica | Resultado |
| --- | --- | --- | --- |
| #30951 — Cadastro de Post | [`test_feature_30951_cadastro_de_post`](../apps/social/tests/functional/test_features.py#L41) | CAs #32123–#32126: publicar pelo feed, conteúdo vazio recusado, autor e data automáticos | Passou |
| #30970 — Consulta de Post no Feed | [`test_feature_30970_consulta_de_post_no_feed`](../apps/social/tests/functional/test_features.py#L61) | CAs #32131–#32133: dados do post, do mais recente ao mais antigo, e mensagem quando vazio | Passou |
| #30971 — Consulta de Post por Usuário | [`test_feature_30971_consulta_de_post_por_usuario`](../apps/social/tests/functional/test_features.py#L77) | CAs #34233–#34236: só os posts do autor, ordem decrescente, paginação e mensagem quando vazio | Passou |
| #30954 — Alteração de Post | [`test_feature_30954_alteracao_de_post`](../apps/social/tests/functional/test_features.py#L96) | CAs #34243–#34246: só o autor edita, campos obrigatórios validados, conteúdo novo exibido e 403 com mensagem para terceiros | Passou |
| #30962 — Arquivação de Post | [`test_feature_30962_arquivacao_de_post`](../apps/social/tests/functional/test_features.py#L119) | CAs #34251–#34254: só o autor arquiva, com confirmação; o post some do feed e os dados ficam no banco | Passou |
| #30963 — Exclusão de Post | [`test_feature_30963_exclusao_de_post`](../apps/social/tests/functional/test_features.py#L142) | CAs #32400–#32405: só o autor exclui, com confirmação, somente por POST, e volta ao feed | Passou |
| #30980 — Cadastro de Comentário em Post | [`test_feature_30980_cadastro_de_comentario_em_post`](../apps/social/tests/functional/test_features.py#L161) | Comentar pela página da publicação; autor e post gravados; contador atualizado | Passou |
| #30981 — Cadastro de Comentário em Comentário | [`test_feature_30981_cadastro_de_comentario_em_comentario`](../apps/social/tests/functional/test_features.py#L177) | CAs #34276–#34279: responder a um comentário, resposta vazia recusada, recuo abaixo do pai e contador | Passou |
| #30976 — Exclusão de Comentário | [`test_feature_30976_exclusao_de_comentario`](../apps/social/tests/functional/test_features.py#L199) | CAs #34268, #34269 e #34271: autor do comentário e autor do post excluem; terceiros não veem o botão | Passou |
| #30978 — Consulta de Comentário | [`test_feature_30978_consulta_de_comentario`](../apps/social/tests/functional/test_features.py#L224) | US #31111: respostas aninhadas exibidas abaixo do pai com recuo | Passou |
| #34263 — Listagem de Comentários | [`test_feature_34263_listagem_de_comentarios`](../apps/social/tests/functional/test_features.py#L242) | CAs #34259–#34262: só os comentários do post, em ordem de criação, total coerente e mensagem quando vazio | Passou |
| #32630 — Curtida em Post | [`test_feature_32630_curtida_em_post`](../apps/social/tests/functional/test_features.py#L261) | CAs #32643–#32646: curtir, repetir sem duplicar, descurtir pelo mesmo botão, estado e total exibidos | Passou |
| #32647 — Consulta de Curtidas em Post | [`test_feature_32647_consulta_de_curtidas_em_post`](../apps/social/tests/functional/test_features.py#L287) | CAs #34285–#34288: lista de quem curtiu com nome e foto, paginação e mensagem quando vazio | Passou |

## Features sem teste funcional

| Feature | Motivo |
| --- | --- |
| #30975 — Alteração de Comentário | Não implementada: não há rota nem tela para editar comentário |
| #30984 — Exclusão de conta seguida | Não implementada: não existe deixar de seguir |
| #30988 — Listagem de contas seguidas | Não implementada |
| #31121 — Listagem de contas (me) seguindo | Não implementada |
| #32653 — Curtida em Comentário | Não implementada: não há modelo nem rota de curtida em comentário |
| #30666 — Acesso ao sistema pelo Facebook | Não implementada |
| #30667 — Acesso ao sistema pelo Google | Não implementada |
| #31145 — Criação de repositório no GitHub | Infraestrutura, sem fluxo de usuário. Coberta pelo unitário `test_repositorio` |
| #32144 — Configuração do uv | Infraestrutura. Coberta pelos unitários de `pyproject.toml`, `.python-version` e `uv.lock` |

Quando essas features forem implementadas, o teste delas entra no `test_features.py` do app correspondente.

Algumas features testadas ainda têm US abertas sem implementação, que o teste atual não cobre: #31095 (voluntários com paginação e ordenação), #31099 (organizadores com paginação e ordenação), #31104 (busca e ordenação no feed), #31096/#31097 (perfil com seguindo e seguidores) e #31109 (exclusão de post com soft delete e reset). O CA #32674 da busca (ignorar maiúsculas e acentos) também não é verificado: a busca atual não ignora acentos.

## Limites da camada HTTP

Os testes usam o cliente HTTP do Django e as páginas alternativas sem JavaScript. Eles não executam JavaScript, modal nem câmera. Por isso, não comprovam o modal de exclusão de evento (CA #31198), a escolha de cancelar o `confirm()` mantendo a inscrição (CA #31573), a remoção do comentário sem recarregar a página (CA #34270) nem a leitura do QRCode pela câmera. Quando o mecanismo existe no HTML, como o `confirm(` nos formulários de cancelar, arquivar e apagar, o teste confere que ele está presente.
