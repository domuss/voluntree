# Testes unitários existentes

Inventário estático da baseline `85375e5b2aa6333983f4c4c594072d176905b670`: **79 métodos de teste** em cinco arquivos. A descoberta padrão do Django encontra **78**; o método de inscrição exige indicação explícita do módulo porque `subscriptionTestCase.py` não corresponde a `test*.py` e a pasta `unit` não contém `__init__.py`.

Os testes existentes são documentados aqui como **testes unitários automatizados**, conforme solicitado. São implementados com `django.test.TestCase`; vários usam Client, banco de teste, views e templates em conjunto. Portanto, não são unidades totalmente isoladas e não comprovam, sozinhos, aceitação funcional, interações de navegador, JavaScript, câmera ou entrega de e-mail. Não há testes implementados nas pastas `integration` e `functional`.

Os vínculos abaixo indicam cobertura relacionada ou parcial, e não aprovação automática do CA. `subTest` continua pertencendo a um método; cada falha de subteste é evidência, não um novo método no total. Arquivos-fonte e testes existentes foram preservados.

Os vínculos de US/CAs abaixo identificam cobertura relacionada; as especificações planejadas ficam no [índice unitário](../README.md). Para executar os testes atuais, usar o runner do Django; o inventário inclui um método fora da descoberta padrão.

## [apps/user/tests.py](../../apps/user/tests.py)

### UserAdminTests — 11 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_list_search_and_filters](../../apps/user/tests.py#L37) | Lista nome/e-mail/tipo/situação; busca por nome/e-mail e filtros de tipo/situação, com subTest. | [US #31092](../funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md); CA #32179, #32180, #32181 |
| [test_password_is_not_exposed](../../apps/user/tests.py#L55) | Confere ausência de senha legível e hash no HTML administrativo. | [US #31092](../funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md); CA #32182 |
| [test_edit_profile_and_ignore_type_and_status_tampering](../../apps/user/tests.py#L61) | Edita nome/e-mail/foto; ignora adulteração de tipo/situação; exige mensagem. CAs 32185 e 32187 são da Sprint 3. | [US #31100](../funcionais/sprint-1/feature-30420-alteracao-dos-dados-do-perfil.md); CA #32188, #32185, #32187 |
| [test_duplicate_email_rejected_on_edit](../../apps/user/tests.py#L76) | Rejeita e-mail já usado, sem diferenciar maiúsculas/minúsculas. CA da Sprint 3. | [US #31100](../funcionais/sprint-1/feature-30420-alteracao-dos-dados-do-perfil.md); CA #32186 |
| [test_create_profiles_and_hash_password](../../apps/user/tests.py#L85) | Cria perfis pelo admin e valida hash da senha; cobertura complementar, não percorre o cadastro público. | [US #31140](../funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md), [US #31141](../funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) |
| [test_creation_requires_document_and_rejects_duplicate_email](../../apps/user/tests.py#L103) | Rejeita criação administrativa sem CPF e com e-mail duplicado; não cobre o formulário público. | [US #31140](../funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md), [US #31141](../funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) |
| [test_physical_deletion_blocked](../../apps/user/tests.py#L115) | Oculta exclusão em lote, recusa URL de exclusão e preserva usuário. | [US #31101](../funcionais/sprint-1/feature-30421-exclusao-do-perfil.md); CA #32192, #32193 |
| [test_deactivate_requires_confirmation_and_reactivate_restores_login](../../apps/user/tests.py#L123) | Confirma desativação, impede autenticação, preserva perfil e restaura login ao reativar. | [US #31101](../funcionais/sprint-1/feature-30421-exclusao-do-perfil.md); CA #32192, #32194, #32195, #32196 |
| [test_view_only_staff_cannot_deactivate](../../apps/user/tests.py#L139) | Valida permissão administrativa: usuário apenas com leitura não pode desativar. | [US #31101](../funcionais/sprint-1/feature-30421-exclusao-do-perfil.md) |
| [test_deactivation_invalidates_existing_admin_access](../../apps/user/tests.py#L150) | Sessão já aberta perde acesso administrativo após desativação. | [US #31101](../funcionais/sprint-1/feature-30421-exclusao-do-perfil.md); CA #32195 |
| [test_confirmation_preserves_select_across_and_filters](../../apps/user/tests.py#L161) | Confirmação preserva seleção em lote e filtro; não desativa o admin fora do conjunto. | [US #31101](../funcionais/sprint-1/feature-30421-exclusao-do-perfil.md); CA #32194 |

## [apps/organization/tests.py](../../apps/organization/tests.py)

### ProjectConfigurationTests — 1 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_uv_configuration_files_exist](../../apps/organization/tests.py#L61) | Verifica existência de pyproject.toml, .python-version e uv.lock; não instala dependências. | [US #32151](README.md#infraestrutura); CA #32146, #32149, #32150 |

### EventFormTests — 4 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_event_form_contains_expected_fields_and_hidden_continue_editing](../../apps/organization/tests.py#L70) | Confere lista exata de campos e input oculto; não compara visualmente os protótipos. | [US #32113](../funcionais/sprint-1/feature-30577-cadastro-de-evento.md), [US #31135](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md); CA #32128, #31201 |
| [test_event_date_uses_visual_datetime_picker](../../apps/organization/tests.py#L92) | Confere tipo datetime-local do widget; não interage com calendário em navegador. | [US #32113](../funcionais/sprint-1/feature-30577-cadastro-de-evento.md), [US #31135](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md); CA #32138, #31208 |
| [test_duration_field_informs_hours](../../apps/organization/tests.py#L97) | Confere placeholder Horas no campo de duração. | [US #32113](../funcionais/sprint-1/feature-30577-cadastro-de-evento.md), [US #31135](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md); CA #32139, #31210 |
| [test_past_event_date_is_invalid](../../apps/organization/tests.py#L102) | Valida rejeição de data passada no EventForm, conforme tarefa 32159. | [US #32113](../funcionais/sprint-1/feature-30577-cadastro-de-evento.md) |

### EventListTests — 7 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_event_list_requires_login](../../apps/organization/tests.py#L127) | Exige redirecionamento de visitante anônimo para login na lista de eventos. | [US #32208](../funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md); CA #32202, #32206 |
| [test_event_list_displays_active_events_with_basic_information](../../apps/organization/tests.py#L135) | Confere título/local/duração/situação e ausência de evento passado; não confere todos os atributos do CA31564. | [US #31125](../funcionais/sprint-1/feature-30538-listagem-dos-eventos.md); CA #31563, #31564 |
| [test_event_list_allows_access_to_details](../../apps/organization/tests.py#L146) | Confere URL e rótulo do link de detalhes na lista. | [US #31125](../funcionais/sprint-1/feature-30538-listagem-dos-eventos.md); CA #31565 |
| [test_event_list_does_not_show_management_actions](../../apps/organization/tests.py#L154) | Confere ausência de editar/excluir na listagem geral. | [US #31125](../funcionais/sprint-1/feature-30538-listagem-dos-eventos.md), [US #32209](../funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md); CA #32207 |
| [test_my_events_lists_only_events_from_authenticated_organization](../../apps/organization/tests.py#L162) | Confere isolamento dos eventos próprios, incluindo encerrados. | [US #31133](../funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md); CA #32216 |
| [test_my_events_shows_create_edit_and_delete_actions](../../apps/organization/tests.py#L171) | Confere links de criação, alteração e exclusão em Meus eventos; não executa as ações. | [US #31133](../funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md), [US #31243](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md), [US #31241](../funcionais/sprint-1/feature-30581-exclusao-de-evento.md); CA #31244, #31239 |
| [test_empty_my_events_informs_user_and_offers_create_action](../../apps/organization/tests.py#L180) | Confere mensagem de lista vazia e ação para criar evento. | [US #31133](../funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md); CA #32219 |

### EventDetailsTests — 6 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_event_details_displays_complete_information_and_availability](../../apps/organization/tests.py#L197) | Confere título/descrição/local/duração/vagas/inscritos e situação; não cobre todos os campos do CA31604. | [US #31124](../funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md); CA #31604, #31606 |
| [test_finished_event_is_identified_as_closed](../../apps/organization/tests.py#L208) | Confere rótulo Encerrado em evento passado. | [US #31124](../funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md); CA #31606 |
| [test_event_not_found_returns_404](../../apps/organization/tests.py#L219) | Espera HTTP404 para slug inexistente; não confere mensagem clara. | [US #31124](../funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md); CA #31607 |
| [test_event_details_allows_return_to_event_list](../../apps/organization/tests.py#L224) | Confere presença de link para a listagem nos detalhes. | [US #31124](../funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md); CA #31608 |
| [test_event_details_allows_organization_to_edit_and_delete](../../apps/organization/tests.py#L229) | Confere links de editar/excluir nos detalhes; não realiza confirmação nem redirecionamento. | [US #31247](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md), [US #31241](../funcionais/sprint-1/feature-30581-exclusao-de-evento.md); CA #31245, #31240 |
| [test_participant_cannot_be_added_twice_to_same_event](../../apps/organization/tests.py#L235) | Tenta repetir participante pela relação antiga Event.participants; não exercita a view atual de inscrição. | [US #31127](../funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md) |

### EventSaveTests — 6 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_create_event_screen_uses_expected_template_and_fields](../../apps/organization/tests.py#L246) | Confere textos, campos, seletor de data e ações; não compara o anexo do protótipo. | [US #32113](../funcionais/sprint-1/feature-30577-cadastro-de-evento.md); CA #32128, #32138 |
| [test_create_event_save_and_exit_redirects_to_my_events](../../apps/organization/tests.py#L256) | Espera redirecionamento para Meus eventos ao salvar novo evento. | [US #32113](../funcionais/sprint-1/feature-30577-cadastro-de-evento.md); CA #32130 |
| [test_create_event_save_and_continue_redirects_to_create_screen](../../apps/organization/tests.py#L264) | Espera retorno ao cadastro; envia continue_editing, enquanto o código atual usa create_more para criar outro evento. | [US #32210](../funcionais/sprint-2/feature-30577-cadastro-de-evento.md); CA #32129 |
| [test_edit_event_screen_uses_expected_template_and_fields](../../apps/organization/tests.py#L276) | Confere tela de alteração, dados existentes, seletor de data e unidade Horas. | [US #31135](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md); CA #31201, #31208, #31210 |
| [test_edit_event_save_and_exit_redirects_to_details](../../apps/organization/tests.py#L287) | Confere persistência do título alterado e redirecionamento para detalhes. | [US #31135](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md); CA #31204 |
| [test_edit_event_save_and_continue_redirects_to_edit_screen](../../apps/organization/tests.py#L299) | Confere persistência e retorno ao formulário do evento alterado. | [US #31135](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md); CA #31205 |

### EventDeleteTests — 4 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_delete_confirmation_without_participants_has_enabled_submit](../../apps/organization/tests.py#L321) | Confere tela e contagem sem inscritos; não demonstra modal nem clique de confirmação. | [US #31241](../funcionais/sprint-1/feature-30581-exclusao-de-evento.md); CA #31198, #31199 |
| [test_delete_confirmation_with_participants_requires_checkbox](../../apps/organization/tests.py#L332) | Confere aviso/checkbox/botão desabilitado com inscritos; não executa JavaScript. | [US #31241](../funcionais/sprint-1/feature-30581-exclusao-de-evento.md); CA #31199 |
| [test_organizer_can_delete_event_from_confirmation](../../apps/organization/tests.py#L345) | Tenta excluir por POST com _method=DELETE e espera retorno à home. | [US #31241](../funcionais/sprint-1/feature-30581-exclusao-de-evento.md) |
| [test_non_organizer_cannot_delete_event](../../apps/organization/tests.py#L356) | Recusa exclusão por outra organização (403 ou 404) e mantém evento; o requisito especifica recurso não encontrado. | [US #32227](../funcionais/sprint-2/feature-30581-exclusao-de-evento.md); CA #31197 |

## [apps/core/tests.py](../../apps/core/tests.py)

### ProfileNavigationTests — 5 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_navigation_matches_profile_on_shared_pages](../../apps/core/tests.py#L36) | Compara links por organização/voluntário/usuário sem perfil em home, eventos e feed; contém 9 subtestes. | [US #32209](../funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md); CA #32207 |
| [test_details_actions_match_profile](../../apps/core/tests.py#L56) | Confere ações de gestão/inscrição por tipo de usuário nos detalhes. | [US #32209](../funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md); CA #32207 |
| [test_subscribed_volunteer_sees_cancellation_action](../../apps/core/tests.py#L76) | Confere troca de botão de inscrição para cancelamento; não cancela inscrição. | [US #31127](../funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md), [US #31128](../funcionais/sprint-2/feature-30542-cancelamento-de-inscricao.md) |
| [test_non_organization_cannot_see_create_action_on_empty_my_events](../../apps/core/tests.py#L85) | Confere ausência de link de criação para voluntário/usuário sem perfil; não prova bloqueio da rota. | [US #32209](../funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md); CA #32207 |
| [test_organization_sees_management_actions_on_my_events](../../apps/core/tests.py#L92) | Confere links de criação/edição/exclusão para organização. | [US #31133](../funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md), [US #31243](../funcionais/sprint-1/feature-30582-alteracao-de-evento.md), [US #31241](../funcionais/sprint-1/feature-30581-exclusao-de-evento.md); CA #31244, #31239 |

## [apps/social/tests.py](../../apps/social/tests.py)

### FeedTests — 8 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_feed_requires_login](../../apps/social/tests.py#L23) | Redireciona acesso anônimo ao feed para login. | [US #32208](../funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md); CA #32202, #32206 |
| [test_create_post_sets_logged_user_as_author](../../apps/social/tests.py#L30) | Cria post com título/conteúdo e autor autenticado; não verifica data automática. | [US #31102](../funcionais/sprint-1/feature-30951-cadastro-de-post.md); CA #32123, #32124 |
| [test_blank_post_is_rejected](../../apps/social/tests.py#L42) | Rejeita conteúdo composto apenas por espaços e não cria post. | [US #31102](../funcionais/sprint-1/feature-30951-cadastro-de-post.md); CA #32125 |
| [test_post_without_title_is_rejected](../../apps/social/tests.py#L51) | Rejeita título composto por espaços; regra mencionada na descrição da US. | [US #31102](../funcionais/sprint-1/feature-30951-cadastro-de-post.md) |
| [test_feed_lists_posts_with_author_type](../../apps/social/tests.py#L60) | Confere títulos, conteúdos e etiquetas ONG/Voluntário; não verifica ordem, datas nem feed vazio. | [US #31103](../funcionais/sprint-1/feature-30970-consulta-de-post-no-feed.md); CA #32131 |
| [test_author_can_delete_own_post](../../apps/social/tests.py#L74) | Autor exclui o próprio post via POST e retorna ao feed. | [US #31108](../funcionais/sprint-1/feature-30963-exclusao-de-post.md); CA #32400, #32403, #32405 |
| [test_user_cannot_delete_someone_elses_post](../../apps/social/tests.py#L83) | Recusa exclusão por outro usuário com HTTP404 e preserva post. | [US #31108](../funcionais/sprint-1/feature-30963-exclusao-de-post.md); CA #32404 |
| [test_delete_requires_post_method](../../apps/social/tests.py#L92) | Recusa GET com HTTP405 e preserva post. | [US #31108](../funcionais/sprint-1/feature-30963-exclusao-de-post.md); CA #32402 |

### SocialInteractionTests — 26 métodos incorporados pelo merge

Esses testes foram inventariados a partir do código; a cobertura relacionada não aprova automaticamente os contratos de aceitação. Com exceção da verificação direta de constraint, usam requisições HTTP e banco, apesar da classificação histórica “unitários”. A US #32648 permanece sem sprint na fonte.

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_like_state_and_count_follow_all_acceptance_criteria](../../apps/social/tests.py#L115) | Verifica JSON, estado renderizado e persistência em like/like/unlike/unlike; GET 405 e ação inválida 400; não executa JavaScript. | #32634; CAs #32643, #32644, #32645, #32646 |
| [test_like_uniqueness_is_enforced_by_database](../../apps/social/tests.py#L128) | Constraint unique_post_like recusa duplicação no banco; teste de componente com banco. | #32634; CAs #32645 |
| [test_anonymous_cannot_mutate](../../apps/social/tests.py#L135) | Anônimo recebe 302 em curtida, comentário, arquivamento e edição; confere ausência de mutações. | #32208, #32634, #31115, #31107, #31106; CAs #32202, #32206 |
| [test_only_owner_can_edit_archive_restore](../../apps/social/tests.py#L146) | Terceiros recebem 403; autor edita preservando autoria, rejeita texto inválido e pode arquivar/restaurar. | #31106, #31107 |
| [test_archive_is_private_reversible_and_blocks_interactions](../../apps/social/tests.py#L161) | Arquivamento preserva registro, retira do feed e bloqueia interações; autor consulta e restaura. | #31107 |
| [test_user_lists_are_filtered_and_paginated](../../apps/social/tests.py#L183) | Filtra posts próprios e verifica paginação em 20 itens. | #31105 |
| [test_create_reply_and_nested_reply_with_authenticated_author](../../apps/social/tests.py#L192) | Cria comentário, resposta e resposta aninhada; autoria vem da sessão e parentesco é preservado. | #31115 |
| [test_invalid_comments_and_cross_post_replies_are_rejected](../../apps/social/tests.py#L207) | Recusa espaços, excesso de 1000 caracteres e resposta ligada a outro post. | #31115 |
| [test_comment_deletion_removes_text_preserves_replies_and_checks_author](../../apps/social/tests.py#L218) | Exclusão lógica apaga texto e mantém respostas; terceiro recusado e comentário excluído não recebe resposta. | #31112, #31115 |
| [test_likes_consultation_has_identity_order_pagination_and_empty_state](../../apps/social/tests.py#L237) | Verifica nomes, ordem, lista vazia e GET obrigatório; este método não cria massa suficiente para atravessar páginas. | #32648 |
| [test_mutations_require_csrf](../../apps/social/tests.py#L249) | Recusa curtida, comentário e arquivamento sem CSRF; este método não contém controle positivo com token. | #32208, #32634, #31115, #31107 |
| [test_counts_are_not_multiplied_by_comments_and_likes_and_text_is_escaped](../../apps/social/tests.py#L256) | Contadores não se multiplicam em joins; conteúdo HTML de comentário é escapado na resposta. | #32634, #31110; CAs #32646 |
| [test_reply_target_must_be_a_valid_identifier](../../apps/social/tests.py#L268) | Recusa identificador de resposta inválido na consulta e na criação. | #31115 |
| [test_put_replaces_fields_and_patch_preserves_omitted_fields](../../apps/social/tests.py#L272) | PUT substitui campos; PATCH preserva omitidos e autor; alterações aparecem no detalhe e feed. | #31106 |
| [test_edit_validates_required_fields_lengths_and_malformed_bodies](../../apps/social/tests.py#L287) | Recusa obrigatórios ausentes, limites excedidos e JSON inválido/sem objeto; preserva registro. | #31106 |
| [test_edit_permission_errors_are_explicit_for_every_method](../../apps/social/tests.py#L306) | GET/POST/PUT/PATCH de terceiro retornam 403 com mensagem e preservam conteúdo. | #31106 |
| [test_edit_accepts_urlencoded_patch_and_existing_form_method_override](../../apps/social/tests.py#L316) | PATCH urlencoded e POST com _method=PATCH preservam campos omitidos. | #31106 |
| [test_user_profile_shows_only_active_posts_in_reverse_chronological_order](../../apps/social/tests.py#L325) | Lista por conta com identificação, ordem, vazio e 404 para conta inativa; exclui posts arquivados e de terceiros. | #31105 |
| [test_archive_json_preserves_data_and_requires_author](../../apps/social/tests.py#L346) | JSON confirma arquivamento; conteúdo, comentários e curtidas persistem; terceiro recusado. | #31107 |
| [test_comment_endpoint_is_post_scoped_chronological_and_paginated](../../apps/social/tests.py#L364) | JSON de comentários isola post, ordena e pagina 22 ativos; excluídos e comentários alheios não entram. | #31110 |
| [test_comment_pages_keep_ancestor_context_without_counting_it_twice](../../apps/social/tests.py#L383) | Pai de outra página aparece como contexto sem duplicar total nem itens JSON. | #31110 |
| [test_json_parent_id_replies_update_count_and_reject_invalid_parents](../../apps/social/tests.py#L397) | Cria resposta JSON 201 com autor da sessão e total; recusa conteúdo inválido e pai de outro post. | #31115 |
| [test_delete_comment_allows_post_owner_and_comment_author_but_hides_button_for_others](../../apps/social/tests.py#L416) | Autor do post ou comentário pode excluir; terceiro não; preserva respostas e repetição não reduz total novamente. | #31112 |
| [test_likes_json_exposes_paginated_profile_summaries_only_for_selected_post](../../apps/social/tests.py#L441) | Lista 22 curtidas em duas páginas, mais recentes primeiro, com nome/foto/link sem e-mail e isolamento por post. | #32648 |
| [test_new_http_methods_require_authentication_and_csrf](../../apps/social/tests.py#L461) | PUT/PATCH/DELETE e consultas exigem login; CSRF sem token 403 e com token permite edição/exclusão. | #32208, #31106, #31112, #31110, #32648, #31105; CAs #32202, #32206 |
| [test_feed_loads_shared_interactions_and_owner_actions_remain_private](../../apps/social/tests.py#L479) | Confere links de perfil/publicações e script real no HTML; editar/arquivar só aparecem ao autor; não executa seguir nem JS. | #31106, #31107, #31116 |

## [apps/volunteer/tests/unit/subscriptionTestCase.py](../../apps/volunteer/tests/unit/subscriptionTestCase.py)

### SubscriptionTestCase — 1 métodos

| Método | Objetivo e limite da verificação | US / CA relacionados |
| --- | --- | --- |
| [test_volunteer_subscribe_event](../../apps/volunteer/tests/unit/subscriptionTestCase.py#L9) | Tentativa de criar vínculo entre evento e voluntário; fixture incompleta e nomes de campos divergentes. | [US #31127](../funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md) |

## Limitações identificadas

- `EventDetailsTests.setUp` e um teste de exclusão usam `event.participants`, removido na migração 0011. A implementação atual usa `Subscription`; esses erros impedem executar os objetivos desses casos.
- O teste de inscrição não fornece os dados obrigatórios de Event e usa `Volunteer`/`Event` em vez dos campos atuais `volunteer`/`event`. O primeiro erro pode ocultar os seguintes.
- O teste de campos do formulário espera uma lista anterior à inclusão de `create_more` e `check_in_activated`.
- Há divergências entre testes e implementação nos redirecionamentos de criação, na filtragem inicial de eventos e no fluxo de exclusão com `_method=DELETE`; os resultados esperados devem seguir os contratos de aceitação aprovados, mesmo quando a implementação divergir.
- Critérios da Sprint 3 (#32185–#32187) aparecem nos testes administrativos atuais, porém ficam fora da aceitação das sprints 1 e 2. A suíte completa é transversal.
- O merge acrescentou cobertura HTTP/componente de curtidas, edição, arquivamento, comentários e consultas sociais. Continua sem teste dedicado da operação de seguir, filtros/ordenação/busca de eventos, credenciamento/QRCode, confirmação visual de exclusão, nem dos cadastros públicos e logout completos. Não há execução real de JavaScript nessa suíte; testes de botões e links não comprovam suas operações.

## Execução dos testes existentes

Descoberta padrão (78 métodos):

```bash
.venv/bin/python manage.py test --noinput --verbosity 2
```

Método adicional de inscrição fora do padrão de descoberta:

```bash
.venv/bin/python manage.py test apps.volunteer.tests.unit.subscriptionTestCase --noinput --verbosity 2
```

Esses comandos executam código existente e não implementam os itens planejados nem comprovam aceitação de navegador. Não somar subTest como método adicional.
