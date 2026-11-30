# Testes funcionais por feature

**Execução:** 22/10/2026, America/Fortaleza, sobre `efe9a17` mais as alterações de testes desta entrega. **Fonte das features:** export "Todos abertos" do OpenProject de 22/10/2026, somado às features já fechadas das Sprints 1 e 2 descritas em [`tests-specs`](../tests-specs/README.md).

Cada feature implementada tem **um teste funcional** que percorre o fluxo principal como o usuário faria: abre as páginas, executa a ação e confere o que aparece na tela e o que ficou gravado, de acordo com os CAs da feature. Esses são os únicos testes da categoria `functional`. Eles ficam em `apps/<app>/tests/functional/test_features.py`:

```bash
.venv/bin/python manage.py test apps --tag=functional --verbosity 2
```

**Resultado:** 37 features com teste. **34 passaram e 3 falharam.** As 3 falhas são divergências da aplicação em relação aos CAs, que os testes detalhados já apontavam em 21/10. Os testes não foram ajustados para passar. Evidência: [functional.log](evidencias/2026-10-22/functional.log).

O teste por feature cobre o fluxo principal de cada feature. Os cenários detalhados das specs, com negativos, limites, permissões e variações, foram retirados da suíte em 22/10. O resultado deles na execução de 21/10 continua nos [relatórios das sprints](README.md#execução-de-21102026).

## Sprint 3 — Execução de 30/11/2026

| Feature | Teste do fluxo principal | O que o teste verifica | Resultado |
| --- | --- | --- | --- |
| [#30420 — Alteração dos dados do perfil](../tests-specs/funcionais/sprint-3/feature-30420-alteracao-dos-dados-do-perfil.md) | [`test_32185_32187_admin_edita_perfil_e_preserva_tipo`](../apps/core/tests/sprint3_audit.py#L157) | Edição de nome, e-mail e foto pelo admin com preservação do tipo. A edição pela aplicação está bloqueada. | Passou |
| [#30577 — Cadastro de evento](../tests-specs/funcionais/sprint-3/feature-30577-cadastro-de-evento.md) | [`test_34940_preserva_responsavel_ao_salvar_edicao`](../apps/core/tests/sprint3_audit.py#L57) | Preservar o vínculo da organização responsável ao salvar a edição. | Falhou |
| [#30579 — Consulta dos meus eventos](../tests-specs/funcionais/sprint-3/feature-30579-consulta-dos-meus-eventos.md) | [`test_responsavel_confirma_cancelamento_sem_apagar_evento_ou_historico`](../apps/organization/tests/functional/test_event_cancellation.py#L31) | Cancelar logicamente e manter inscrições e histórico. | Passou |
| [#30667 — Acesso ao sistema pelo Google](../tests-specs/funcionais/sprint-3/feature-30667-acesso-ao-sistema-pelo-google.md) | [`test_social_volunteer_created_once_with_reviewed_name_and_unusable_password`](../apps/user/tests/functional/test_allauth.py#L93) | Primeiro acesso e login posterior com Google simulado, sem duplicar a conta. | Passou |
| [#30909 — Consulta de perfil de usuário](../tests-specs/funcionais/sprint-3/feature-30909-consulta-de-perfil-de-usuario.md) | [`test_31097_34638_totais_sociais_nos_perfis`](../apps/core/tests/sprint3_audit.py#L125) | Exibir Seguidores no próprio perfil com um vínculo gravado. | Falhou |
| [#30938 — Listagem de voluntários por evento](../tests-specs/funcionais/sprint-3/feature-30938-listagem-de-voluntarios-por-evento.md) | [`test_31095_34631_segunda_pagina_precisa_ser_distinta`](../apps/core/tests/sprint3_audit.py#L80) | Navegar para a segunda página de voluntários do evento. | Falhou |
| [#30939 — Listagem de organizações por evento (organizadoras)](../tests-specs/funcionais/sprint-3/feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md) | [`test_31099_34634_organizadores_precisam_paginar`](../apps/core/tests/sprint3_audit.py#L95) | Navegar para a segunda página de organizadores do evento. | Falhou |
| [#30963 — Exclusão de Post](../tests-specs/funcionais/sprint-3/feature-30963-exclusao-de-post.md) | [`test_soft_delete_and_reset_preserve_every_relationship_and_first_timestamp`](../apps/social/tests.py#L545) | Arquivar e restaurar com preservação das relações e das datas. | Passou |
| [#30970 — Consulta de Post no Feed](../tests-specs/funcionais/sprint-3/feature-30970-consulta-de-post-no-feed.md) | [`test_search_matches_title_and_text_excludes_archived_and_cleans`](../apps/social/tests.py#L515) | Busca por título ou conteúdo, posts visíveis e estado sem resultado. | Passou |
| [#30978 — Consulta de Comentário](../tests-specs/funcionais/sprint-3/feature-30978-consulta-de-comentario.md) | [`test_nested_comments_paginate_with_parent_context_and_isolate_posts`](../apps/social/tests.py#L571) | Hierarquia, paginação, pai como contexto e isolamento por post. | Passou |
| [#30984 — Exclusão de conta seguida](../tests-specs/funcionais/sprint-3/feature-30984-exclusao-de-conta-seguida.md) | [`test_31117_34643_acao_deixar_de_seguir_no_perfil`](../apps/core/tests/sprint3_audit.py#L143) | Encontrar a ação Deixar de seguir no perfil seguido. | Falhou |
| [#30988 — Listagem de contas seguidas](../tests-specs/funcionais/sprint-3/feature-30988-listagem-de-contas-seguidas.md) | — | Listar somente as contas seguidas pela sessão. A rota está pendente. | Bloqueado |
| [#30998 — Listagem de inscrições](../tests-specs/funcionais/sprint-3/feature-30998-listagem-de-inscricoes.md) | [`test_qr_code_corresponde_a_inscricao_selecionada_na_lista`](../apps/volunteer/tests/functional/test_subscription_qrcode.py#L20) | Abrir o QR Code de cada inscrição a partir da listagem. | Passou |
| [#31121 — Listagem de contas (me) seguindo](../tests-specs/funcionais/sprint-3/feature-31121-listagem-de-contas-me-seguindo.md) | — | Listar somente os seguidores da sessão. A rota está pendente. | Bloqueado |
| [#31144 — Criação de projeto Django](../tests-specs/funcionais/sprint-3/feature-31144-criacao-de-projeto-django.md) | [`test_anonymous_receives_css_logo_and_scripts_without_login`](../apps/core/tests/functional/test_staticfiles.py#L31) | Entregar arquivos coletados na configuração local de produção. A instância no Render ficou sem execução. | Passou |
| [#32224 — Busca de evento](../tests-specs/funcionais/sprint-3/feature-32224-busca-de-evento.md) | [`test_34655_unaccent_em_titulo_e_descricao`](../apps/core/tests/sprint3_audit.py#L35) | Buscar título e descrição sem distinção de caixa ou acentos no PostgreSQL. | Passou |
| [#32616 — Credenciamento do evento](../tests-specs/funcionais/sprint-3/feature-32616-credenciamento-do-evento.md) | [`test_credenciamento_existente_atualiza_situacao_e_indicadores`](../apps/organization/tests/functional/test_attendance.py#L162) | Confirmar presença e atualizar a situação e os totais na tela de acompanhamento. | Passou |
| [#34974 — Permitir que voluntários marquem interesse em eventos](../tests-specs/funcionais/sprint-3/feature-34974-interesse-em-eventos.md) | [`test_mark_remove_update_details_and_personal_list`](../apps/volunteer/tests/test_interests.py#L30) | Marcar e remover interesse a partir dos detalhes e da lista pessoal. | Passou |
| [#35019 — Doações via Pix para ONGs](../tests-specs/funcionais/sprint-3/feature-35019-doacoes-via-pix.md) | [`test_doador_consulta_valores_atuais_e_instrucoes`](../apps/user/tests/functional/test_pix.py#L71) | Exibir Doar, dados Pix atuais e instruções no perfil da organização. | Passou |

Cada linha aponta para o teste de referência da feature ou para o fluxo que ficou bloqueado. As demais variações e camadas estão no relatório. As tabelas seguintes pertencem à execução de 22/10. [Relatório da Sprint 3](sprint-3.md).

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
