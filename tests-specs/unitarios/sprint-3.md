# Especificações de testes unitários — Sprint 3

[Índice de unitários](README.md) · [Plano funcional](../funcionais/sprint-3/README.md) · [Resultados e evidências](../../reports/sprint-3.md#casos-e-evidências-unitárias)

## Davi Leite Alencar Bezerra

As unidades abaixo usam `SimpleTestCase`. As variações de um mesmo método são executadas como subtestes. As regras de persistência e unicidade da configuração Pix são verificadas no teste funcional com banco.

### Unidade: SPEC-S3-US35020-formulario-pix — Validar os campos de divulgação Pix

**Feature:** #35019. **US:** #35020. **Alvo:** `OrganizationPixForm`. **Objetivo:** validar os campos de divulgação e preservar a chave cadastrada.

| Variação | Entrada e ação | Resultado esperado | Método |
| --- | --- | --- | --- |
| V01 | Validar chave `Doacoes+Pix@EXAMPLE.com` com espaços nas extremidades e enviar também um identificador de ONG | Chave preservada. Os dados limpos contêm chave e beneficiário. | [`test_chave_e_preservada_e_organizacao_do_envio_e_ignorada`](../../apps/organization/tests/unit/test_forms.py#L82) |
| V02 | Validar chave ou beneficiário vazio ou só com espaços | Erro no campo correspondente. | [`test_chave_e_beneficiario_exigem_conteudo`](../../apps/organization/tests/unit/test_forms.py#L91) |
| V03 | Validar chave com LF, CR ou CRLF | Erro no campo da chave. | [`test_chave_recusa_quebras_de_linha`](../../apps/organization/tests/unit/test_forms.py#L102) |
| V04 | Validar ambos os campos com 255 caracteres e, em seguida, enviar 256 em cada campo separadamente | 255 aceito. 256 gera erro de tamanho no campo excedido. | [`test_limite_de_tamanho_e_aplicado_aos_dois_campos`](../../apps/organization/tests/unit/test_forms.py#L112) |

### Unidade: SPEC-S3-US35021-CA35032-dados-completos — Identificar configuração Pix completa

**Feature:** #35019. **US:** #35021. **CA:** #35032. **Alvo:** `OrganizationPix.has_complete_data`. **Objetivo:** identificar configurações aptas à divulgação.

| Variação | Estado do modelo e ação | Resultado esperado |
| --- | --- | --- |
| V01 | Consultar a propriedade com chave e beneficiário preenchidos | `True` |
| V02 | Consultar a propriedade com chave ou beneficiário vazio ou só com espaços | `False` para cada campo incompleto |

**Método:** [`test_dados_completos_exigem_chave_e_beneficiario`](../../apps/organization/tests/unit/test_models.py#L101).

### Unidade: SPEC-S3-US35020-CA35038-propriedade — Autorizar a ONG titular do perfil

**Feature:** #35019. **US:** #35020. **CA:** #35038. **Alvo:** `OwnOrganizationProfileRequiredMixin.test_func()`. **Objetivo:** exigir perfil de ONG e titularidade do perfil solicitado.

| Variação | Usuário e perfil solicitado | Resultado esperado | Método |
| --- | --- | --- | --- |
| V01 | ONG e seu próprio perfil | `True` | [`test_aceita_ong_dona_do_perfil`](../../apps/organization/tests/unit/test_views.py#L258) |
| V02 | ONG e perfil de outra conta | `False` | [`test_recusa_ong_em_perfil_de_outra_conta`](../../apps/organization/tests/unit/test_views.py#L263) |
| V03 | Voluntária e seu próprio perfil | `False` | [`test_recusa_conta_sem_ong_mesmo_no_proprio_perfil`](../../apps/organization/tests/unit/test_views.py#L268) |

### Unidade: SPEC-S3-US35085-disponibilidade — Determinar disponibilidade do QR Code

**Melhoria:** #33377. **US:** #35085. **Alvo:** `Subscription.can_generate_qr_code`. **Objetivo:** aplicar a combinação entre credenciamento e cancelamento à disponibilidade do QR Code.

| Variação | Credenciamento | Evento cancelado | Resultado ao ler a propriedade |
| --- | --- | --- | --- |
| V01 | Habilitado | Não | `True` |
| V02 | Desabilitado | Não | `False` |
| V03 | Habilitado | Sim | `False` |
| V04 | Desabilitado | Sim | `False` |

**Método:** [`test_qr_code_exige_check_in_habilitado_e_evento_sem_cancelamento`](../../apps/volunteer/tests/unit/test_models.py#L29).

## Arthur Araújo, Mariana Sarinho e Clara Almeida

[Resultados e evidências](../../reports/sprint-3.md#testes-unitários).

### Unidade: SPEC-S3-US31139-configuracao-unitaria — Carregar a configuração de login pelo Google

**Sprint:** Sprint 3. **Feature:** #30667. **US:** #31139.

**Objetivo:** Carregar a configuração de login pelo Google. [Especificação funcional](../funcionais/sprint-3/feature-30667-acesso-ao-sistema-pelo-google.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Google desabilitado | `config.settings` | Carregar a configuração sem credenciais. | O provedor fica desabilitado. |
| V02 | Google habilitado, credenciais incompletas | `config.settings` | Carregar a configuração. | Erro de configuração. |
| V03 | Google habilitado, credenciais completas | `config.settings` | Carregar a configuração. | O provedor usa os valores configurados. |

**Métodos:** [`test_google_disabled_needs_no_credentials`](../../apps/user/tests/unit/test_social_settings.py#L22) · [`test_enabled_google_requires_both_credentials`](../../apps/user/tests/unit/test_social_settings.py#L25) · [`test_enabled_google_uses_settings_based_configuration`](../../apps/user/tests/unit/test_social_settings.py#L31).

### Unidade: SPEC-S3-US31139-provedores-unitarios — Filtrar as opções de conexão

**Sprint:** Sprint 3. **Feature:** #30667. **US:** #31139.

**Objetivo:** Filtrar as opções de conexão. [Especificação funcional](../funcionais/sprint-3/feature-30667-acesso-ao-sistema-pelo-google.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Google já conectado | `apps.user.templatetags.social_accounts` | Obter a lista de provedores disponíveis. | Remover Google e preservar a ordem das demais opções. |
| V02 | Nenhuma conexão | `apps.user.templatetags.social_accounts` | Obter as opções. | Manter todos os provedores. |
| V03 | Provedores OIDC distintos | `apps.user.templatetags.social_accounts` | Filtrar opções por identidade do provedor. | Preservar as identidades distintas. |

**Métodos:** [`test_excludes_connected_provider_and_keeps_other_options_in_order`](../../apps/user/tests/unit/test_social_accounts_tags.py#L9) · [`test_no_connections_keeps_all_available_providers`](../../apps/user/tests/unit/test_social_accounts_tags.py#L21) · [`test_preserves_different_openid_connect_provider_ids`](../../apps/user/tests/unit/test_social_accounts_tags.py#L16).

### Unidade: SPEC-S3-US34668-consultas — Carregar dados da presença sem consultas por linha

**Sprint:** Sprint 3. **Feature:** #32616. **US:** #34668.

**Objetivo:** Carregar dados da presença sem consultas por linha. [Especificação funcional](../funcionais/sprint-3/feature-32616-credenciamento-do-evento.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Evento com vários participantes | `EventAttendanceList` | Montar a consulta de presença. | A consulta carrega os usuários sem busca adicional por participante. |
| V02 | Participantes com avatares | `EventAttendanceList` | Renderizar a lista com as relações carregadas. | O template evita buscar organização por participante. |

**Métodos:** [`test_consulta_carrega_usuarios_sem_consultas_por_participante`](../../apps/organization/tests/unit/test_views.py#L81) · [`test_template_com_avatares_nao_consulta_organizacao_por_participante`](../../apps/organization/tests/unit/test_views.py#L67).

### Unidade: SPEC-S3-US34669-estado — Combinar estado do evento, data e vagas

**Sprint:** Sprint 3. **Feature:** #30579. **US:** #34669.

**Objetivo:** Combinar estado do evento, data e vagas. [Especificação funcional](../funcionais/sprint-3/feature-30579-consulta-dos-meus-eventos.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Evento futuro com vagas e sem cancelamento | `Event.is_active` | Ler a propriedade. | Evento ativo. |
| V02 | Evento lotado, iniciado ou cancelado | `Event.is_active` | Ler a propriedade em cada condição. | Evento inativo. |

**Métodos:** [`test_is_active_considera_data_vagas_e_cancelamento`](../../apps/organization/tests/unit/test_eventos.py#L17).

### Unidade: SPEC-S3-US34670-formatacao-csv — Formatar e preservar as células do CSV

**Sprint:** Sprint 3. **Feature:** #32616. **US:** #34670.

**Objetivo:** Formatar e preservar as células do CSV. [Especificação funcional](../funcionais/sprint-3/feature-32616-credenciamento-do-evento.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Texto comum com acentos, aspas e quebras | `apps.organization.exports` | Formatar célula e interpretar o CSV. | Valores comuns preservados. |
| V02 | Prefixos de fórmula ou caracteres de controle | `apps.organization.exports` | Formatar a célula. | O valor é preservado como texto seguro. |
| V03 | Título com componentes de caminho | `apps.organization.exports` | Montar um nome de arquivo de exportação. | Nome sem componentes de caminho injetados. |

**Métodos:** [`test_textos_comuns_preservam_acentos_espacos_aspas_e_quebras`](../../apps/organization/tests/unit/test_exports.py#L26) · [`test_formulas_inclusive_apos_espacos_controles_e_formatacao`](../../apps/organization/tests/unit/test_exports.py#L14) · [`test_metadados_do_evento_nao_injetam_caminhos_ou_cabecalhos_no_nome`](../../apps/organization/tests/unit/test_exports.py#L45).

### Unidade: SPEC-S3-BUG33378-consulta — Montar o contexto do credenciamento próprio

**Sprint:** Sprint 3. **Feature:** #32616. **Bug:** #33378.

**Objetivo:** Montar o contexto do credenciamento próprio. [Especificação funcional](../funcionais/sprint-3/feature-32616-credenciamento-do-evento.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Inscrição da própria sessão | `EventDetails` | Consultar o contexto dos detalhes. | Disponibilizar a própria inscrição e as vagas. |
| V02 | Somente outra conta inscrita | `EventDetails` | Consultar o mesmo contexto como visitante autenticado. | A inscrição alheia não marca a sessão como inscrita. |

**Métodos:** [`test_voluntario_inscrito_ve_a_propria_inscricao_e_as_vagas`](../../apps/organization/tests/unit/test_views.py#L181) · [`test_inscricao_de_outra_pessoa_nao_marca_o_voluntario`](../../apps/organization/tests/unit/test_views.py#L188).

### Unidade: SPEC-S3-US31109-visibilidade — Determinar visibilidade de posts arquivados

**Sprint:** Sprint 3. **Feature:** #30963. **US:** #31109.

**Objetivo:** Determinar visibilidade de posts arquivados. [Especificação funcional](../funcionais/sprint-3/feature-30963-exclusao-de-post.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Post arquivado e sessão da conta autora | `visible_post` | Consultar a publicação pelo ID com a sessão da conta. | Incluir o post arquivado para o autor. |
| V02 | Post arquivado e outra sessão | `visible_post` | Consultar a mesma publicação por ID. | Excluir o post arquivado para terceiros. |

**Métodos:** [`test_post_arquivado_so_e_visivel_para_o_autor`](../../apps/social/tests/unit/test_views.py#L91).

### Unidade: SPEC-S3-US31111-contexto — Montar o contexto dos comentários aninhados

**Sprint:** Sprint 3. **Feature:** #30978. **US:** #31111.

**Objetivo:** Montar o contexto dos comentários aninhados. [Especificação funcional](../funcionais/sprint-3/feature-30978-consulta-de-comentario.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Respostas no mesmo post | `detail_context` | Carregar a árvore. | Respostas aparecem abaixo do pai com recuo limitado. |
| V02 | Pai excluído ou em outra página | `detail_context` | Preparar a página que contém as respostas. | Manter o pai como contexto e fora da contagem indevida. |
| V03 | Comentários de outro post | `detail_context` | Montar a lista para o post alvo. | Isolar os comentários ao mesmo post. |

**Métodos:** [`test_respostas_ficam_abaixo_do_pai_com_recuo_limitado`](../../apps/social/tests/unit/test_views.py#L100) · [`test_pai_excluido_continua_como_contexto_da_resposta`](../../apps/social/tests/unit/test_views.py#L118) · [`test_comentarios_de_outro_post_nao_entram_no_contexto`](../../apps/social/tests/unit/test_views.py#L127).

### Unidade: SPEC-S3-US31099-ordem-nos-detalhes — Ordenar as organizações nos detalhes

**Sprint:** Sprint 3. **Feature:** #30939. **US:** #31099.

**Objetivo:** Ordenar as organizações nos detalhes. [Especificação funcional](../funcionais/sprint-3/feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Única | Organizações cadastradas fora da ordem de nome | `EventDetails` | Montar o contexto da consulta básica. | O contexto ordena as organizações por nome. |

**Métodos:** [`test_organizadoras_vem_ordenadas_pelo_nome`](../../apps/organization/tests/unit/test_views.py#L202).

### Unidade: SPEC-S3-US31100-CA32186-formulario — Validar e-mail durante edição no admin

**Sprint:** Sprint 3. **Feature:** #30420. **US:** #31100. **CA:** #32186.

**Objetivo:** Validar e-mail durante edição no admin. [Especificação funcional](../funcionais/sprint-3/feature-30420-alteracao-dos-dados-do-perfil.md).

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Próprio e-mail com caixa diferente | `AdminUserChangeForm` | Validar o formulário de edição. | Aceitar o endereço normalizado da própria conta. |
| V02 | E-mail de outra conta | `AdminUserChangeForm` | Validar o formulário de edição. | Rejeitar o endereço ocupado por outro usuário. |

**Métodos:** [`test_edicao_aceita_o_proprio_email_normalizado`](../../apps/user/tests/unit/test_admin.py#L128) · [`test_edicao_recusa_email_de_outra_conta`](../../apps/user/tests/unit/test_admin.py#L133).
