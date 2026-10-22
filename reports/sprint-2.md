# Relatório funcional - Sprint 2

> **Atualização de 22/10/2026:** os testes HTTP detalhados citados abaixo foram movidos de `functional` para `integration`, sem mudança nas asserções. Os links já apontam para os arquivos novos. Os testes `test_ca32206_*` foram unidos aos `test_ca32202_*`, que executam as mesmas asserções e agora registram os dois CAs. Os resultados e as linhas de log continuam sendo da execução de 21/10.

**Execução atual:** 21/10/2026, America/Fortaleza. **Baseline da aplicação:** `ba85bf88498f7aa6a69a8d345adbff12a840dbef`. **Organização:** por app, pastas `unit` e `functional`, runner padrão do Django.

**Ambiente:** Python 3.14.7, Django 6.1.1, SQLite temporário e e-mail locmem. T0 funcional: 14/05/2030 09:00 -03:00. Não há dependência de navegador na suíte atual.

## Resultado e escopo

São 82 casos nas specs desta sprint. Os 214 itens previstos para HTTP têm métodos correspondentes: **184 Passou e 30 Falhou**. Não houve bloqueios de ambiente ou itens HTTP sem execução. Quando várias rotas, verbos ou verificações cobrem a mesma variação, qualquer falha torna essa variação Falhou.

As verificações HTTP desta sprint correspondem a 341 métodos, incluindo componentes persistentes do plano anterior que agora pertencem a `functional`. Regressões sem ID de spec e verificações adicionais estão no [consolidado por app](README.md); não são atribuídas artificialmente a uma sprint.

### Métodos identificados desta sprint por app

| App | Testes | Passou | Falhou |
| --- | ---: | ---: | ---: |
| core | 129 | 107 | 22 |
| organization | 86 | 69 | 17 |
| volunteer | 10 | 3 | 7 |
| user | 29 | 29 | 0 |
| social | 87 | 87 | 0 |

**Parecer:** há falhas em relação aos contratos aprovados. A execução não comprova conclusão integral da sprint. Não foi fornecido MTP com limiares formais de aprovação.

## Casos e evidências por app

A tabela apresenta o resultado da verificação funcional HTTP, não aprovação automática de todos os critérios visuais da feature. O link da spec contém as pré-condições e o esperado; os métodos e os logs mostram a verificação executada. As rotas e métodos expandidos aparecem individualmente no log.


### core

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [SPEC-S2-US32208-CA32202](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V01 | Home → Login | Passou: asserções satisfeitas | [`test_ca32202_core_home_get`](../apps/core/tests/integration/test_geral.py#L88); [log L74](evidencias/functional.log#L74) (1 métodos) |
| [SPEC-S2-US32208-CA32202](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V02 | Listagem e detalhes de eventos → Login | Passou: asserções satisfeitas | [`test_ca32202_event_event_details_get`](../apps/core/tests/integration/test_geral.py#L88); [log L96](evidencias/functional.log#L96) (2 métodos) |
| [SPEC-S2-US32208-CA32202](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V03 | Gestão de eventos → Login | Passou: asserções satisfeitas | [`test_ca32202_event_check_in_get`](../apps/core/tests/integration/test_geral.py#L88); [log L76](evidencias/functional.log#L76) (12 métodos) |
| [SPEC-S2-US32208-CA32202](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V04 | Inscrições e QRCode → Login | AssertionError: Rota privada prevista sem implementação: volunteer:qrcode_generate | [`test_ca32202_volunteer_qrcode_generate_post`](../apps/core/tests/integration/test_geral.py#L88); [log L154](evidencias/functional.log#L154) (5 métodos) |
| [SPEC-S2-US32208-CA32202](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V05 | Feed e ações em posts → Login | Passou: asserções satisfeitas | [`test_ca32202_social_add_comment_get`](../apps/core/tests/integration/test_geral.py#L88); [log L104](evidencias/functional.log#L104) (24 métodos) |
| [SPEC-S2-US32208-CA32202](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V06 | Admin protegido → Login do admin | AssertionError: False is not true : /user/login/?next=/admin/user/user/add/ | [`test_ca32202_admin_user_user_add_get`](../apps/core/tests/integration/test_geral.py#L88); [log L56](evidencias/functional.log#L56) (11 métodos) |
| [SPEC-S2-US32208-CA32206](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V01 | Home → Login | Passou: asserções satisfeitas | [`test_ca32206_core_home_get`](../apps/core/tests/integration/test_geral.py#L88); [log L184](evidencias/functional.log#L184) (1 métodos) |
| [SPEC-S2-US32208-CA32206](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V02 | Listagem e detalhes de eventos → Login | Passou: asserções satisfeitas | [`test_ca32206_event_event_details_get`](../apps/core/tests/integration/test_geral.py#L88); [log L206](evidencias/functional.log#L206) (2 métodos) |
| [SPEC-S2-US32208-CA32206](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V03 | Gestão de eventos → Login | Passou: asserções satisfeitas | [`test_ca32206_event_check_in_get`](../apps/core/tests/integration/test_geral.py#L88); [log L186](evidencias/functional.log#L186) (12 métodos) |
| [SPEC-S2-US32208-CA32206](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V04 | Inscrições e QRCode → Login | AssertionError: Rota privada prevista sem implementação: volunteer:qrcode_generate | [`test_ca32206_volunteer_qrcode_generate_post`](../apps/core/tests/integration/test_geral.py#L88); [log L264](evidencias/functional.log#L264) (5 métodos) |
| [SPEC-S2-US32208-CA32206](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V05 | Feed e ações em posts → Login | Passou: asserções satisfeitas | [`test_ca32206_social_add_comment_get`](../apps/core/tests/integration/test_geral.py#L88); [log L214](evidencias/functional.log#L214) (24 métodos) |
| [SPEC-S2-US32208-CA32206](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V06 | Admin protegido → Login do admin | AssertionError: False is not true : /user/login/?next=/admin/user/user/add/ | [`test_ca32206_admin_user_user_add_get`](../apps/core/tests/integration/test_geral.py#L88); [log L166](evidencias/functional.log#L166) (11 métodos) |
| [SPEC-S2-US32208-csrf-mutacoes](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V01 | POST criar/editar evento → 403; sem mutação | Passou: asserções satisfeitas | [`test_csrf_create`](../apps/core/tests/integration/test_geral.py#L158); [log L272](evidencias/functional.log#L272) (2 métodos) |
| [SPEC-S2-US32208-csrf-mutacoes](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V02 | POST inscrição/cancelamento → 403; sem mutação | Passou: asserções satisfeitas | [`test_csrf_subscribe`](../apps/core/tests/integration/test_geral.py#L158); [log L280](evidencias/functional.log#L280) (2 métodos) |
| [SPEC-S2-US32208-csrf-mutacoes](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V03 | POST excluir post → 403; sem mutação | Passou: asserções satisfeitas | [`test_csrf_delete_post`](../apps/core/tests/integration/test_geral.py#L158); [log L276](evidencias/functional.log#L276) (1 métodos) |
| [SPEC-S2-US32208-csrf-mutacoes](../tests-specs/funcionais/sprint-2/feature-32199-protecao-de-rotas-privadas.md) / V04 | POST com _method=DELETE de evento → 403; sem mutação | AssertionError: Esperado 403 por CSRF ausente; aplicação lançou TypeError: object of type 'NoneType' has no len() | [`test_csrf_delete_event`](../apps/core/tests/integration/test_geral.py#L158); [log L274](evidencias/functional.log#L274) (1 métodos) |
| [SPEC-S2-US32209-CA32204](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V01 | POST inscrição → Acesso recusado | Passou: asserções satisfeitas | [`test_role_volunteer_subscribe_post`](../apps/core/tests/integration/test_geral.py#L130); [log L308](evidencias/functional.log#L308) (1 métodos) |
| [SPEC-S2-US32209-CA32204](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V02 | POST cancelamento → Acesso recusado | Passou: asserções satisfeitas | [`test_role_volunteer_unsubscribe_post`](../apps/core/tests/integration/test_geral.py#L130); [log L310](evidencias/functional.log#L310) (1 métodos) |
| [SPEC-S2-US32209-CA32204](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V03 | GET minhas inscrições → Acesso recusado | Passou: asserções satisfeitas | [`test_role_volunteer_mySubscriptions_get`](../apps/core/tests/integration/test_geral.py#L130); [log L304](evidencias/functional.log#L304) (1 métodos) |
| [SPEC-S2-US32209-CA32204](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V04 | GET QRCode → Acesso recusado | Passou: asserções satisfeitas | [`test_role_volunteer_qrcode_get`](../apps/core/tests/integration/test_geral.py#L130); [log L306](evidencias/functional.log#L306) (1 métodos) |
| [SPEC-S2-US32209-CA32205](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V01 | GET/POST cadastro de evento → Acesso recusado | Passou: asserções satisfeitas | [`test_role_event_create_event_get`](../apps/core/tests/integration/test_geral.py#L130); [log L290](evidencias/functional.log#L290) (2 métodos) |
| [SPEC-S2-US32209-CA32205](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V02 | GET/POST alteração de evento → Acesso recusado | Passou: asserções satisfeitas | [`test_role_event_edit_event_get`](../apps/core/tests/integration/test_geral.py#L130); [log L298](evidencias/functional.log#L298) (2 métodos) |
| [SPEC-S2-US32209-CA32205](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V03 | GET/DELETE exclusão de evento → Acesso recusado | Passou: asserções satisfeitas | [`test_role_event_delete_event_delete`](../apps/core/tests/integration/test_geral.py#L130); [log L294](evidencias/functional.log#L294) (2 métodos) |
| [SPEC-S2-US32209-CA32205](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V04 | GET Meus eventos → Acesso recusado | AssertionError: 200 != 403 | [`test_role_event_list_my_events_get`](../apps/core/tests/integration/test_geral.py#L130); [log L302](evidencias/functional.log#L302) (1 métodos) |
| [SPEC-S2-US32209-CA32205](../tests-specs/funcionais/sprint-2/feature-32200-protecao-de-rotas-especificas-org-e-vol.md) / V05 | GET/POST credenciamento → Acesso recusado | Passou: asserções satisfeitas | [`test_role_event_check_in_get`](../apps/core/tests/integration/test_geral.py#L130); [log L286](evidencias/functional.log#L286) (2 métodos) |

#### Evidências das falhas

**SPEC-S2-US32208-CA32202** - 10 ocorrência(s). [`test_ca32202_admin_user_user_add_get`](../apps/core/tests/integration/test_geral.py#L88); [log L56](evidencias/functional.log#L56).

```text
apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_add_get
SPEC-S2-US32208-CA32202 / V06:admin:user_user_add:GET
AssertionError: False is not true : /user/login/?next=/admin/user/user/add/
```

**SPEC-S2-US32208-CA32206** - 10 ocorrência(s). [`test_ca32206_admin_user_user_add_get`](../apps/core/tests/integration/test_geral.py#L88); [log L166](evidencias/functional.log#L166).

```text
apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_add_get
SPEC-S2-US32208-CA32206 / V06:admin:user_user_add:GET
AssertionError: False is not true : /user/login/?next=/admin/user/user/add/
```

**SPEC-S2-US32208-csrf-mutacoes** - 1 ocorrência(s). [`test_csrf_delete_event`](../apps/core/tests/integration/test_geral.py#L158); [log L274](evidencias/functional.log#L274).

```text
apps.core.tests.functional.test_geral.GeneralHTTPTests.test_csrf_delete_event
SPEC-S2-US32208-csrf-mutacoes / V04:delete_event
AssertionError: Esperado 403 por CSRF ausente; aplicação lançou TypeError: object of type 'NoneType' has no len()
```

**SPEC-S2-US32209-CA32205** - 1 ocorrência(s). [`test_role_event_list_my_events_get`](../apps/core/tests/integration/test_geral.py#L130); [log L302](evidencias/functional.log#L302).

```text
apps.core.tests.functional.test_geral.GeneralHTTPTests.test_role_event_list_my_events_get
SPEC-S2-US32209-CA32205 / V04:event:list_my_events:GET
AssertionError: 200 != 403
```


### organization

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V01 | Título; Crescente → E1, E2, E3 | Passou: asserções satisfeitas | [`test_ordenar_titulo_crescente`](../apps/organization/tests/integration/test_eventos.py#L723); [log L497](evidencias/functional.log#L497) (1 métodos) |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V02 | Título; Decrescente → E3, E2, E1 | Passou: asserções satisfeitas | [`test_ordenar_titulo_decrescente`](../apps/organization/tests/integration/test_eventos.py#L727); [log L499](evidencias/functional.log#L499) (1 métodos) |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V03 | Data; Crescente → E2, E1, E3 | Passou: asserções satisfeitas | [`test_ordenar_data_crescente`](../apps/organization/tests/integration/test_eventos.py#L731); [log L489](evidencias/functional.log#L489) (1 métodos) |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V04 | Data; Decrescente → E3, E1, E2 | Passou: asserções satisfeitas | [`test_ordenar_data_decrescente`](../apps/organization/tests/integration/test_eventos.py#L735); [log L491](evidencias/functional.log#L491) (1 métodos) |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V05 | Duração; Crescente → E3, E1, E2 | Passou: asserções satisfeitas | [`test_ordenar_duracao_crescente`](../apps/organization/tests/integration/test_eventos.py#L739); [log L493](evidencias/functional.log#L493) (1 métodos) |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V06 | Duração; Decrescente → E2, E1, E3 | Passou: asserções satisfeitas | [`test_ordenar_duracao_decrescente`](../apps/organization/tests/integration/test_eventos.py#L743); [log L495](evidencias/functional.log#L495) (1 métodos) |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V07 | Total de vagas; Crescente → E2, E3, E1 | Passou: asserções satisfeitas | [`test_ordenar_vagas_crescente`](../apps/organization/tests/integration/test_eventos.py#L747); [log L501](evidencias/functional.log#L501) (1 métodos) |
| [SPEC-S2-US31126-CA32221](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V08 | Total de vagas; Decrescente → E1, E3, E2 | Passou: asserções satisfeitas | [`test_ordenar_vagas_decrescente`](../apps/organization/tests/integration/test_eventos.py#L751); [log L503](evidencias/functional.log#L503) (1 métodos) |
| [SPEC-S2-US31126-CA32223](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V01 | Data = D+7 → E1 | Passou: asserções satisfeitas | [`test_filtrar_data_exata`](../apps/organization/tests/integration/test_eventos.py#L755); [log L473](evidencias/functional.log#L473) (1 métodos) |
| [SPEC-S2-US31126-CA32223](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V02 | Duração mínima = 4h → E2 e E3 | Passou: asserções satisfeitas | [`test_filtrar_duracao_minima`](../apps/organization/tests/integration/test_eventos.py#L759); [log L477](evidencias/functional.log#L477) (1 métodos) |
| [SPEC-S2-US31126-CA32223](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V03 | Duração máxima = 2h → E1 | Passou: asserções satisfeitas | [`test_filtrar_duracao_maxima`](../apps/organization/tests/integration/test_eventos.py#L763); [log L475](evidencias/functional.log#L475) (1 métodos) |
| [SPEC-S2-US31126-CA32223](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V04 | Aberto = sim → E1 e E2 | Passou: asserções satisfeitas | [`test_filtrar_abertos`](../apps/organization/tests/integration/test_eventos.py#L767); [log L471](evidencias/functional.log#L471) (1 métodos) |
| [SPEC-S2-US31126-CA32223](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V05 | Aberto = não → E3 | Passou: asserções satisfeitas | [`test_filtrar_encerrados`](../apps/organization/tests/integration/test_eventos.py#L771); [log L479](evidencias/functional.log#L479) (1 métodos) |
| [SPEC-S2-US31126-CA32223](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V06 | Data = D+30 → Mensagem de ausência de eventos | Passou: asserções satisfeitas | [`test_filtrar_sem_resultados`](../apps/organization/tests/integration/test_eventos.py#L775); [log L481](evidencias/functional.log#L481) (1 métodos) |
| [TC-S2-MEL33366-home-eventos](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / unica | Abrir eventos ao acessar a home | Passou: asserções satisfeitas | [`test_redirecionar_home_para_eventos`](../apps/organization/tests/integration/test_eventos.py#L827); [log L515](evidencias/functional.log#L515) (1 métodos) |
| [SPEC-S2-MEL33367-paginacao](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V01 | Próxima, da página 1 para 2 → Página 2; 4 registros | Passou: asserções satisfeitas | [`test_paginar_preservando_busca_filtros_e_ordenacao_proxima`](../apps/organization/tests/integration/test_eventos.py#L703); [log L509](evidencias/functional.log#L509) (1 métodos) |
| [SPEC-S2-MEL33367-paginacao](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V02 | Anterior, da página 2 para 1 → Página 1; 4 registros | Passou: asserções satisfeitas | [`test_paginar_preservando_busca_filtros_e_ordenacao_anterior`](../apps/organization/tests/integration/test_eventos.py#L707); [log L505](evidencias/functional.log#L505) (1 métodos) |
| [SPEC-S2-MEL33367-paginacao](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V03 | Última, da página 1 para 14 → Página 14; 1 registro | Passou: asserções satisfeitas | [`test_paginar_preservando_busca_filtros_e_ordenacao_ultima`](../apps/organization/tests/integration/test_eventos.py#L711); [log L513](evidencias/functional.log#L513) (1 métodos) |
| [SPEC-S2-MEL33367-paginacao](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V04 | Primeira, da página 14 para 1 → Página 1; 4 registros | Passou: asserções satisfeitas | [`test_paginar_preservando_busca_filtros_e_ordenacao_primeira`](../apps/organization/tests/integration/test_eventos.py#L715); [log L507](evidencias/functional.log#L507) (1 métodos) |
| [SPEC-S2-MEL33367-paginacao](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V05 | Ir para página 7 → Página 7; indicação atual e 4 registros | Passou: asserções satisfeitas | [`test_paginar_preservando_busca_filtros_e_ordenacao_salto`](../apps/organization/tests/integration/test_eventos.py#L719); [log L511](evidencias/functional.log#L511) (1 métodos) |
| [SPEC-S2-US31126-fronteira-temporal](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V01 | 1 segundo antes do término → Aberto | AssertionError: True != False | [`test_classificar_estado_temporal_um_segundo_antes_do_termino`](../apps/organization/tests/integration/test_eventos.py#L779); [log L467](evidencias/functional.log#L467) (1 métodos) |
| [SPEC-S2-US31126-fronteira-temporal](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V02 | Exatamente no término → Encerrado | Passou: asserções satisfeitas | [`test_classificar_estado_temporal_no_instante_do_termino`](../apps/organization/tests/integration/test_eventos.py#L783); [log L465](evidencias/functional.log#L465) (1 métodos) |
| [SPEC-S2-US31126-fronteira-temporal](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V03 | 1 segundo após término → Encerrado | Passou: asserções satisfeitas | [`test_classificar_estado_temporal_um_segundo_apos_termino`](../apps/organization/tests/integration/test_eventos.py#L787); [log L469](evidencias/functional.log#L469) (1 métodos) |
| [SPEC-S2-US31126-parametros-invalidos](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V01 | event_date_e=nao-e-data → 400 | AssertionError: 500 != 400 | [`test_tratar_parametro_data_invalida`](../apps/organization/tests/integration/test_eventos.py#L791); [log L517](evidencias/functional.log#L517) (1 métodos) |
| [SPEC-S2-US31126-parametros-invalidos](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V02 | duration_gte=abc → 400 | AssertionError: 500 != 400 | [`test_tratar_parametro_duracao_nao_inteira`](../apps/organization/tests/integration/test_eventos.py#L795); [log L519](evidencias/functional.log#L519) (1 métodos) |
| [SPEC-S2-US31126-parametros-invalidos](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V03 | duration_lte=-1 → 400 | AssertionError: 200 != 400 | [`test_tratar_parametro_duracao_negativa`](../apps/organization/tests/integration/test_eventos.py#L799); [log L521](evidencias/functional.log#L521) (1 métodos) |
| [SPEC-S2-US31126-parametros-invalidos](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V04 | order_by=desconhecido → 200; ordenar por título crescente | Passou: asserções satisfeitas | [`test_tratar_parametro_ordenacao_desconhecida_usa_titulo`](../apps/organization/tests/integration/test_eventos.py#L803); [log L525](evidencias/functional.log#L525) (1 métodos) |
| [SPEC-S2-US31126-parametros-invalidos](../tests-specs/funcionais/sprint-2/feature-30538-listagem-dos-eventos.md) / V05 | order=xyz → 400 | AssertionError: 200 != 400 | [`test_tratar_parametro_operador_invalido`](../apps/organization/tests/integration/test_eventos.py#L807); [log L523](evidencias/functional.log#L523) (1 métodos) |
| [TC-S2-US32210-CA32129](../tests-specs/funcionais/sprint-2/feature-30577-cadastro-de-evento.md) / unica | Salvar evento e continuar criando | Passou: asserções satisfeitas | [`test_salvar_e_continuar_criando_com_formulario_vazio`](../apps/organization/tests/integration/test_eventos.py#L858); [log L339](evidencias/functional.log#L339) (1 métodos) |
| [TC-S2-US32210-CA32211](../tests-specs/funcionais/sprint-2/feature-30577-cadastro-de-evento.md) / unica | Associar automaticamente a organização criadora | Passou: asserções satisfeitas | [`test_associar_automaticamente_organizacao_criadora`](../apps/organization/tests/integration/test_eventos.py#L862); [log L327](evidencias/functional.log#L327) (1 métodos) |
| [SPEC-S2-BUG33365-preservar-organizadores](../tests-specs/funcionais/sprint-2/feature-30577-cadastro-de-evento.md) / V01 | Salvar e sair → Mesmo conjunto de organizadoras | AssertionError: Items in the second set but not the first: | [`test_preservar_organizacoes_ao_editar_descricao_salvar_e_sair`](../apps/organization/tests/integration/test_eventos.py#L613); [log L399](evidencias/functional.log#L399) (1 métodos) |
| [SPEC-S2-BUG33365-preservar-organizadores](../tests-specs/funcionais/sprint-2/feature-30577-cadastro-de-evento.md) / V02 | Salvar e continuar editando → Mesmo conjunto de organizadoras | AssertionError: Items in the second set but not the first: | [`test_preservar_organizacoes_ao_editar_descricao_continuar_editando`](../apps/organization/tests/integration/test_eventos.py#L617); [log L397](evidencias/functional.log#L397) (1 métodos) |
| [SPEC-S2-MEL33376-organizacao-na-selecao](../tests-specs/funcionais/sprint-2/feature-30577-cadastro-de-evento.md) / V01 | Criação → Ocultar Casa Amiga; vinculá-la ao criar | AssertionError: 1 unexpectedly found in [1, 2] | [`test_omitir_organizacao_atual_e_preservar_vinculo_na_criacao`](../apps/organization/tests/integration/test_eventos.py#L834); [log L329](evidencias/functional.log#L329) (1 métodos) |
| [SPEC-S2-MEL33376-organizacao-na-selecao](../tests-specs/funcionais/sprint-2/feature-30577-cadastro-de-evento.md) / V02 | Edição → Ocultar Casa Amiga; preservar vínculo existente | AssertionError: 1 unexpectedly found in [1, 2] | [`test_omitir_organizacao_atual_e_preservar_vinculo_na_edicao`](../apps/organization/tests/integration/test_eventos.py#L838); [log L331](evidencias/functional.log#L331) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V01 | Título; Crescente → E1, E2, E3 | Passou: asserções satisfeitas | [`test_ordenar_titulo_crescente`](../apps/organization/tests/integration/test_eventos.py#L869); [log L555](evidencias/functional.log#L555) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V02 | Título; Decrescente → E3, E2, E1 | Passou: asserções satisfeitas | [`test_ordenar_titulo_decrescente`](../apps/organization/tests/integration/test_eventos.py#L873); [log L557](evidencias/functional.log#L557) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V03 | Data; Crescente → E2, E1, E3 | Passou: asserções satisfeitas | [`test_ordenar_data_crescente`](../apps/organization/tests/integration/test_eventos.py#L877); [log L547](evidencias/functional.log#L547) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V04 | Data; Decrescente → E3, E1, E2 | Passou: asserções satisfeitas | [`test_ordenar_data_decrescente`](../apps/organization/tests/integration/test_eventos.py#L881); [log L549](evidencias/functional.log#L549) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V05 | Duração; Crescente → E3, E1, E2 | Passou: asserções satisfeitas | [`test_ordenar_duracao_crescente`](../apps/organization/tests/integration/test_eventos.py#L885); [log L551](evidencias/functional.log#L551) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V06 | Duração; Decrescente → E2, E1, E3 | Passou: asserções satisfeitas | [`test_ordenar_duracao_decrescente`](../apps/organization/tests/integration/test_eventos.py#L889); [log L553](evidencias/functional.log#L553) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V07 | Total de vagas; Crescente → E2, E3, E1 | Passou: asserções satisfeitas | [`test_ordenar_vagas_crescente`](../apps/organization/tests/integration/test_eventos.py#L893); [log L559](evidencias/functional.log#L559) (1 métodos) |
| [SPEC-S2-US32155-CA32220](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V08 | Total de vagas; Decrescente → E1, E3, E2 | Passou: asserções satisfeitas | [`test_ordenar_vagas_decrescente`](../apps/organization/tests/integration/test_eventos.py#L897); [log L561](evidencias/functional.log#L561) (1 métodos) |
| [SPEC-S2-US32155-CA32222](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V01 | Data = D+7 → E1 | Passou: asserções satisfeitas | [`test_filtrar_data_exata`](../apps/organization/tests/integration/test_eventos.py#L901); [log L531](evidencias/functional.log#L531) (1 métodos) |
| [SPEC-S2-US32155-CA32222](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V02 | Duração mínima = 4h → E2 e E3 | Passou: asserções satisfeitas | [`test_filtrar_duracao_minima`](../apps/organization/tests/integration/test_eventos.py#L905); [log L535](evidencias/functional.log#L535) (1 métodos) |
| [SPEC-S2-US32155-CA32222](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V03 | Duração máxima = 2h → E1 | Passou: asserções satisfeitas | [`test_filtrar_duracao_maxima`](../apps/organization/tests/integration/test_eventos.py#L909); [log L533](evidencias/functional.log#L533) (1 métodos) |
| [SPEC-S2-US32155-CA32222](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V04 | Aberto = sim → E1 e E2 | Passou: asserções satisfeitas | [`test_filtrar_abertos`](../apps/organization/tests/integration/test_eventos.py#L913); [log L529](evidencias/functional.log#L529) (1 métodos) |
| [SPEC-S2-US32155-CA32222](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V05 | Aberto = não → E3 | Passou: asserções satisfeitas | [`test_filtrar_encerrados`](../apps/organization/tests/integration/test_eventos.py#L917); [log L537](evidencias/functional.log#L537) (1 métodos) |
| [SPEC-S2-US32155-CA32222](../tests-specs/funcionais/sprint-2/feature-30579-consulta-dos-meus-eventos.md) / V06 | Data = D+30 → Mensagem de ausência de eventos | Passou: asserções satisfeitas | [`test_filtrar_sem_resultados`](../apps/organization/tests/integration/test_eventos.py#L921); [log L539](evidencias/functional.log#L539) (1 métodos) |
| [SPEC-S2-US32227-CA31197](../tests-specs/funcionais/sprint-2/feature-30581-exclusao-de-evento.md) / V01 | Casa Amiga, organizadora → Excluir após confirmação | Passou: asserções satisfeitas | [`test_autorizar_exclusao_para_organizadora`](../apps/organization/tests/integration/test_eventos.py#L562); [log L451](evidencias/functional.log#L451) (1 métodos) |
| [SPEC-S2-US32227-CA31197](../tests-specs/funcionais/sprint-2/feature-30581-exclusao-de-evento.md) / V02 | ONG Vizinha, não organizadora → Recusar e informar recurso não encontrado; manter evento | Passou: asserções satisfeitas | [`test_autorizar_exclusao_negar_para_outra_organizacao`](../apps/organization/tests/integration/test_eventos.py#L566); [log L449](evidencias/functional.log#L449) (1 métodos) |
| [SPEC-S2-BUG33362-edicao-alheia](../tests-specs/funcionais/sprint-2/feature-30582-alteracao-de-evento.md) / V01 | GET formulário de edição → 404; sem mutação | Passou: asserções satisfeitas | [`test_recusar_edicao_de_evento_alheio_get`](../apps/organization/tests/integration/test_eventos.py#L589); [log L401](evidencias/functional.log#L401) (1 métodos) |
| [SPEC-S2-BUG33362-edicao-alheia](../tests-specs/funcionais/sprint-2/feature-30582-alteracao-de-evento.md) / V02 | POST com dados válidos alterados → 404; sem mutação | Passou: asserções satisfeitas | [`test_recusar_edicao_de_evento_alheio_post`](../apps/organization/tests/integration/test_eventos.py#L593); [log L403](evidencias/functional.log#L403) (1 métodos) |
| [SPEC-S2-BUG33364-acoes-por-organizador](../tests-specs/funcionais/sprint-2/feature-30582-alteracao-de-evento.md) / V01 | Detalhes como organizadora → Editar/excluir presentes | Passou: asserções satisfeitas | [`test_mostrar_acoes_apenas_para_organizadora_detalhes_proprios`](../apps/organization/tests/integration/test_eventos.py#L597); [log L389](evidencias/functional.log#L389) (1 métodos) |
| [SPEC-S2-BUG33364-acoes-por-organizador](../tests-specs/funcionais/sprint-2/feature-30582-alteracao-de-evento.md) / V02 | Detalhes como outra ONG → Editar/excluir ausentes | Passou: asserções satisfeitas | [`test_mostrar_acoes_apenas_para_organizadora_outra_organizacao`](../apps/organization/tests/integration/test_eventos.py#L601); [log L393](evidencias/functional.log#L393) (1 métodos) |
| [SPEC-S2-BUG33364-acoes-por-organizador](../tests-specs/funcionais/sprint-2/feature-30582-alteracao-de-evento.md) / V03 | Detalhes como voluntário → Editar/excluir ausentes | Passou: asserções satisfeitas | [`test_mostrar_acoes_apenas_para_organizadora_voluntario`](../apps/organization/tests/integration/test_eventos.py#L605); [log L395](evidencias/functional.log#L395) (1 métodos) |
| [SPEC-S2-BUG33364-acoes-por-organizador](../tests-specs/funcionais/sprint-2/feature-30582-alteracao-de-evento.md) / V04 | Meus eventos como organizadora → Só eventos próprios e suas ações | Passou: asserções satisfeitas | [`test_mostrar_acoes_apenas_para_organizadora_meus_eventos`](../apps/organization/tests/integration/test_eventos.py#L609); [log L391](evidencias/functional.log#L391) (1 métodos) |
| [TC-S2-US31094-CA32487](../tests-specs/funcionais/sprint-2/feature-30938-listagem-de-voluntarios-por-evento.md) / unica | Identificar voluntário pelo nome | Passou: asserções satisfeitas | [`test_identificar_inscrito_pelo_nome`](../apps/organization/tests/integration/test_eventos.py#L967); [log L569](evidencias/functional.log#L569) (1 métodos) |
| [TC-S2-US31094-CA32489](../tests-specs/funcionais/sprint-2/feature-30938-listagem-de-voluntarios-por-evento.md) / unica | Informar evento sem voluntários | Passou: asserções satisfeitas | [`test_informar_evento_sem_voluntarios`](../apps/organization/tests/integration/test_eventos.py#L971); [log L571](evidencias/functional.log#L571) (1 métodos) |
| [TC-S2-US31094-isolamento-voluntarios](../tests-specs/funcionais/sprint-2/feature-30938-listagem-de-voluntarios-por-evento.md) / unica | Isolar voluntários pelo evento selecionado | Passou: asserções satisfeitas | [`test_isolar_inscritos_pelo_evento`](../apps/organization/tests/integration/test_eventos.py#L975); [log L573](evidencias/functional.log#L573) (1 métodos) |
| [TC-S2-US31098-CA32494](../tests-specs/funcionais/sprint-2/feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md) / unica | Identificar organização pelo nome | Passou: asserções satisfeitas | [`test_identificar_organizacao_pelo_nome`](../apps/organization/tests/integration/test_eventos.py#L982); [log L563](evidencias/functional.log#L563) (1 métodos) |
| [TC-S2-US31098-CA32496](../tests-specs/funcionais/sprint-2/feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md) / unica | Informar evento sem organização vinculada | Passou: asserções satisfeitas | [`test_informar_evento_sem_organizadoras`](../apps/organization/tests/integration/test_eventos.py#L986); [log L565](evidencias/functional.log#L565) (1 métodos) |
| [TC-S2-US31098-isolamento-organizacoes](../tests-specs/funcionais/sprint-2/feature-30939-listagem-de-organizacoes-por-evento-organizadoras.md) / unica | Isolar organizações pelo evento selecionado | Passou: asserções satisfeitas | [`test_isolar_organizadoras_pelo_evento`](../apps/organization/tests/integration/test_eventos.py#L990); [log L567](evidencias/functional.log#L567) (1 métodos) |
| [TC-S2-US32225-CA32672](../tests-specs/funcionais/sprint-2/feature-32224-busca-de-evento.md) / unica | Pesquisar evento pelo campo de busca | Passou: asserções satisfeitas | [`test_buscar_titulo_pelo_campo_de_busca`](../apps/organization/tests/integration/test_eventos.py#L960); [log L325](evidencias/functional.log#L325) (1 métodos) |
| [SPEC-S2-US32225-CA32673](../tests-specs/funcionais/sprint-2/feature-32224-busca-de-evento.md) / V01 | Mutirão → E1, por título | Passou: asserções satisfeitas | [`test_buscar_no_titulo_ou_na_descricao_titulo`](../apps/organization/tests/integration/test_eventos.py#L944); [log L323](evidencias/functional.log#L323) (1 métodos) |
| [SPEC-S2-US32225-CA32673](../tests-specs/funcionais/sprint-2/feature-32224-busca-de-evento.md) / V02 | Projeto → E2, por descrição | Passou: asserções satisfeitas | [`test_buscar_no_titulo_ou_na_descricao_descricao`](../apps/organization/tests/integration/test_eventos.py#L948); [log L317](evidencias/functional.log#L317) (1 métodos) |
| [SPEC-S2-US32225-CA32673](../tests-specs/funcionais/sprint-2/feature-32224-busca-de-evento.md) / V03 | verde → E1 e E2 | Passou: asserções satisfeitas | [`test_buscar_no_titulo_ou_na_descricao_termo_em_ambos`](../apps/organization/tests/integration/test_eventos.py#L952); [log L319](evidencias/functional.log#L319) (1 métodos) |
| [SPEC-S2-US32225-CA32673](../tests-specs/funcionais/sprint-2/feature-32224-busca-de-evento.md) / V04 | inexistente-xyz → Nenhum resultado e mensagem informativa | Passou: asserções satisfeitas | [`test_buscar_no_titulo_ou_na_descricao_termo_sem_resultado`](../apps/organization/tests/integration/test_eventos.py#L956); [log L321](evidencias/functional.log#L321) (1 métodos) |
| [TC-S2-US32622-CA32619](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / unica | Credenciar voluntário pela leitura do QRCode | Passou: asserções satisfeitas | [`test_confirmar_presenca_e_mostrar_na_lista`](../apps/organization/tests/integration/test_eventos.py#L688); [log L355](evidencias/functional.log#L355) (1 métodos) |
| [SPEC-S2-US32622-CA32620](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V01 | Credenciamento ativado → Configuração ativa | Passou: asserções satisfeitas | [`test_permitir_credenciamento_opcional_ativado`](../apps/organization/tests/integration/test_eventos.py#L842); [log L333](evidencias/functional.log#L333) (2 métodos) |
| [SPEC-S2-US32622-CA32620](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V02 | Credenciamento desativado → Configuração inativa | Passou: asserções satisfeitas | [`test_permitir_credenciamento_opcional_desativado`](../apps/organization/tests/integration/test_eventos.py#L846); [log L335](evidencias/functional.log#L335) (2 métodos) |
| [TC-S2-US32680-CA32621](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / unica | Mostrar confirmação de presença na inscrição | Passou: asserções satisfeitas | [`test_mostrar_presenca_persistida_na_inscricao`](../apps/organization/tests/integration/test_eventos.py#L696); [log L363](evidencias/functional.log#L363) (1 métodos) |
| [SPEC-S2-BUG33378-presenca-nos-detalhes](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V01 | Clara ainda sem presença → Não credenciada | AssertionError: False is not true : Couldn't find 'Não credenciado' in the following response | [`test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_sem_presenca`](../apps/organization/tests/integration/test_eventos.py#L640); [log L359](evidencias/functional.log#L359) (1 métodos) |
| [SPEC-S2-BUG33378-presenca-nos-detalhes](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V02 | Somente João credenciado → Clara continua não credenciada | AssertionError: False is not true : Couldn't find 'Não credenciado' in the following response | [`test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_somente_outro_credenciado`](../apps/organization/tests/integration/test_eventos.py#L644); [log L361](evidencias/functional.log#L361) (1 métodos) |
| [SPEC-S2-BUG33378-presenca-nos-detalhes](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V03 | Clara credenciada → Credenciamento/presença confirmado | AssertionError: False is not true : Couldn't find 'Credenciado' in the following response | [`test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_com_presenca_propria`](../apps/organization/tests/integration/test_eventos.py#L648); [log L357](evidencias/functional.log#L357) (1 métodos) |
| [SPEC-S2-US32622-janela-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V01 | 1 segundo antes do início → 409; sem presença | AssertionError: 302 != 409 | [`test_validar_janela_temporal_antes_do_inicio`](../apps/organization/tests/integration/test_eventos.py#L668); [log L375](evidencias/functional.log#L375) (1 métodos) |
| [SPEC-S2-US32622-janela-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V02 | Exatamente no início → 302; presença registrada | Passou: asserções satisfeitas | [`test_validar_janela_temporal_no_inicio`](../apps/organization/tests/integration/test_eventos.py#L672); [log L381](evidencias/functional.log#L381) (1 métodos) |
| [SPEC-S2-US32622-janela-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V03 | 1 segundo antes do término → 302; presença registrada | Passou: asserções satisfeitas | [`test_validar_janela_temporal_antes_do_termino`](../apps/organization/tests/integration/test_eventos.py#L676); [log L377](evidencias/functional.log#L377) (1 métodos) |
| [SPEC-S2-US32622-janela-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V04 | Exatamente no término → 409; sem presença | AssertionError: 302 != 409 | [`test_validar_janela_temporal_no_termino`](../apps/organization/tests/integration/test_eventos.py#L680); [log L383](evidencias/functional.log#L383) (1 métodos) |
| [SPEC-S2-US32622-janela-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V05 | 1 segundo após término → 409; sem presença | AssertionError: 302 != 409 | [`test_validar_janela_temporal_apos_termino`](../apps/organization/tests/integration/test_eventos.py#L684); [log L379](evidencias/functional.log#L379) (1 métodos) |
| [TC-S2-US32622-repeticao-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / unica | Preservar primeira confirmação de presença | AssertionError: datet[19 chars]5, 21, 12, 1, tzinfo=datetime.timezone.utc) != datet[19 chars]5, 21, 9, 0, tzinfo=zoneinfo.ZoneInfo(key='America/Fortaleza')) | [`test_preservar_primeiro_instante_ao_repetir_confirmacao`](../apps/organization/tests/integration/test_eventos.py#L692); [log L365](evidencias/functional.log#L365) (1 métodos) |
| [SPEC-S2-US32622-autorizacao-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V01 | Organização Vizinha não organizadora → 404 | Passou: asserções satisfeitas | [`test_recusar_credenciamento_outra_organizacao`](../apps/organization/tests/integration/test_eventos.py#L652); [log L371](evidencias/functional.log#L371) (1 métodos) |
| [SPEC-S2-US32622-autorizacao-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V02 | Clara voluntária tenta credenciar → 403 | Passou: asserções satisfeitas | [`test_recusar_credenciamento_voluntario`](../apps/organization/tests/integration/test_eventos.py#L656); [log L373](evidencias/functional.log#L373) (1 métodos) |
| [SPEC-S2-US32622-autorizacao-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V03 | Voluntário existente, mas sem inscrição no evento → 404 | AssertionError: 500 != 404 | [`test_recusar_credenciamento_alvo_sem_inscricao`](../apps/organization/tests/integration/test_eventos.py#L660); [log L367](evidencias/functional.log#L367) (1 métodos) |
| [SPEC-S2-US32622-autorizacao-credenciamento](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V04 | Evento com credenciamento desativado → 404 | Passou: asserções satisfeitas | [`test_recusar_credenciamento_credenciamento_desativado`](../apps/organization/tests/integration/test_eventos.py#L664); [log L369](evidencias/functional.log#L369) (1 métodos) |

#### Evidências das falhas

**SPEC-S2-MEL33376-organizacao-na-selecao** - 2 ocorrência(s). [`test_omitir_organizacao_atual_e_preservar_vinculo_na_criacao`](../apps/organization/tests/integration/test_eventos.py#L834); [log L329](evidencias/functional.log#L329).

```text
apps.organization.tests.functional.test_eventos.CadastroEventoTests.test_omitir_organizacao_atual_e_preservar_vinculo_na_criacao
SPEC-S2-MEL33376-organizacao-na-selecao / V01
AssertionError: 1 unexpectedly found in [1, 2]
```

**SPEC-S2-BUG33378-presenca-nos-detalhes** - 3 ocorrência(s). [`test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_com_presenca_propria`](../apps/organization/tests/integration/test_eventos.py#L648); [log L357](evidencias/functional.log#L357).

```text
apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_com_presenca_propria
SPEC-S2-BUG33378-presenca-nos-detalhes / V03
AssertionError: False is not true : Couldn't find 'Credenciado' in the following response
```

**TC-S2-US32622-repeticao-credenciamento** - 1 ocorrência(s). [`test_preservar_primeiro_instante_ao_repetir_confirmacao`](../apps/organization/tests/integration/test_eventos.py#L692); [log L365](evidencias/functional.log#L365).

```text
apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_preservar_primeiro_instante_ao_repetir_confirmacao
TC-S2-US32622-repeticao-credenciamento / unica
AssertionError: datet[19 chars]5, 21, 12, 1, tzinfo=datetime.timezone.utc) != datet[19 chars]5, 21, 9, 0, tzinfo=zoneinfo.ZoneInfo(key='America/Fortaleza'))
```

**SPEC-S2-US32622-autorizacao-credenciamento** - 1 ocorrência(s). [`test_recusar_credenciamento_alvo_sem_inscricao`](../apps/organization/tests/integration/test_eventos.py#L660); [log L367](evidencias/functional.log#L367).

```text
apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_recusar_credenciamento_alvo_sem_inscricao
SPEC-S2-US32622-autorizacao-credenciamento / V03
AssertionError: 500 != 404
```

**SPEC-S2-US32622-janela-credenciamento** - 3 ocorrência(s). [`test_validar_janela_temporal_antes_do_inicio`](../apps/organization/tests/integration/test_eventos.py#L668); [log L375](evidencias/functional.log#L375).

```text
apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_validar_janela_temporal_antes_do_inicio
SPEC-S2-US32622-janela-credenciamento / V01
AssertionError: 302 != 409
```

**SPEC-S2-BUG33365-preservar-organizadores** - 2 ocorrência(s). [`test_preservar_organizacoes_ao_editar_descricao_continuar_editando`](../apps/organization/tests/integration/test_eventos.py#L617); [log L397](evidencias/functional.log#L397).

```text
apps.organization.tests.functional.test_eventos.EdicaoEventoTests.test_preservar_organizacoes_ao_editar_descricao_continuar_editando
SPEC-S2-BUG33365-preservar-organizadores / V02
AssertionError: Items in the second set but not the first:
```

**SPEC-S2-US31126-fronteira-temporal** - 1 ocorrência(s). [`test_classificar_estado_temporal_um_segundo_antes_do_termino`](../apps/organization/tests/integration/test_eventos.py#L779); [log L467](evidencias/functional.log#L467).

```text
apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_classificar_estado_temporal_um_segundo_antes_do_termino
SPEC-S2-US31126-fronteira-temporal / V01
AssertionError: True != False
```

**SPEC-S2-US31126-parametros-invalidos** - 4 ocorrência(s). [`test_tratar_parametro_data_invalida`](../apps/organization/tests/integration/test_eventos.py#L791); [log L517](evidencias/functional.log#L517).

```text
apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_tratar_parametro_data_invalida
SPEC-S2-US31126-parametros-invalidos / V01
AssertionError: 500 != 400
```


### volunteer

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S2-US31128-cancelamento](../tests-specs/funcionais/sprint-2/feature-30542-cancelamento-de-inscricao.md) / unica | Cancelar a própria inscrição após confirmar | Passou: asserções satisfeitas | [`test_cancelar_apenas_inscricao_propria_e_voltar_para_listagem`](../apps/volunteer/tests/integration/test_inscricoes.py#L300); [log L987](evidencias/functional.log#L987) (1 métodos) |
| [TC-S2-US31129-listagem](../tests-specs/funcionais/sprint-2/feature-30998-listagem-de-inscricoes.md) / unica | Listar inscrições do usuário autenticado | Passou: asserções satisfeitas | [`test_listar_apenas_inscricoes_do_usuario_autenticado`](../apps/volunteer/tests/integration/test_inscricoes.py#L382); [log L1014](evidencias/functional.log#L1014) (1 métodos) |
| [TC-S2-US31129-lista-vazia](../tests-specs/funcionais/sprint-2/feature-30998-listagem-de-inscricoes.md) / unica | Informar ausência de inscrições | Passou: asserções satisfeitas | [`test_informar_ausencia_de_inscricoes`](../apps/volunteer/tests/integration/test_inscricoes.py#L378); [log L1012](evidencias/functional.log#L1012) (1 métodos) |
| [TC-S2-US32680-CA32618](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / unica | Gerar QRCode da inscrição para credenciamento | AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio). | [`test_gerar_codigo_da_inscricao_correta`](../apps/volunteer/tests/integration/test_inscricoes.py#L285); [log L1021](evidencias/functional.log#L1021) (1 métodos) |
| [TC-S2-US32680-email](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / unica | Enviar QRCode por e-mail | AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio). | [`test_enviar_png_ao_proprio_email_uma_vez_por_acao`](../apps/volunteer/tests/integration/test_inscricoes.py#L289); [log L1019](evidencias/functional.log#L1019) (1 métodos) |
| [SPEC-S2-US32680-autorizacao-qrcode](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V01 | Anônimo → 302 para login | AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio). | [`test_recusar_consulta_e_geracao_anonimo`](../apps/volunteer/tests/integration/test_inscricoes.py#L265); [log L1023](evidencias/functional.log#L1023) (1 métodos) |
| [SPEC-S2-US32680-autorizacao-qrcode](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V02 | Organização autenticada → 403 por perfil | AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio). | [`test_recusar_consulta_e_geracao_organizacao`](../apps/volunteer/tests/integration/test_inscricoes.py#L269); [log L1029](evidencias/functional.log#L1029) (1 métodos) |
| [SPEC-S2-US32680-autorizacao-qrcode](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V03 | João sem inscrição nesse evento → 404 | AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio). | [`test_recusar_consulta_e_geracao_voluntario_sem_inscricao`](../apps/volunteer/tests/integration/test_inscricoes.py#L273); [log L1031](evidencias/functional.log#L1031) (1 métodos) |
| [SPEC-S2-US32680-autorizacao-qrcode](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V04 | Clara inscrita; credenciamento desativado → 404 | AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio). | [`test_recusar_consulta_e_geracao_credenciamento_desativado`](../apps/volunteer/tests/integration/test_inscricoes.py#L277); [log L1025](evidencias/functional.log#L1025) (1 métodos) |
| [SPEC-S2-US32680-autorizacao-qrcode](../tests-specs/funcionais/sprint-2/feature-32616-credenciamento-do-evento.md) / V05 | Slug de evento inexistente → 404 | AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio). | [`test_recusar_consulta_e_geracao_evento_inexistente`](../apps/volunteer/tests/integration/test_inscricoes.py#L281); [log L1027](evidencias/functional.log#L1027) (1 métodos) |

#### Evidências das falhas

**TC-S2-US32680-email** - 1 ocorrência(s). [`test_enviar_png_ao_proprio_email_uma_vez_por_acao`](../apps/volunteer/tests/integration/test_inscricoes.py#L289); [log L1019](evidencias/functional.log#L1019).

```text
apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_enviar_png_ao_proprio_email_uma_vez_por_acao
TC-S2-US32680-email / unica
AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio).
```

**TC-S2-US32680-CA32618** - 1 ocorrência(s). [`test_gerar_codigo_da_inscricao_correta`](../apps/volunteer/tests/integration/test_inscricoes.py#L285); [log L1021](evidencias/functional.log#L1021).

```text
apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_gerar_codigo_da_inscricao_correta
TC-S2-US32680-CA32618 / unica
AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio).
```

**SPEC-S2-US32680-autorizacao-qrcode** - 5 ocorrência(s). [`test_recusar_consulta_e_geracao_anonimo`](../apps/volunteer/tests/integration/test_inscricoes.py#L265); [log L1023](evidencias/functional.log#L1023).

```text
apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_recusar_consulta_e_geracao_anonimo
SPEC-S2-US32680-autorizacao-qrcode / V01
AssertionError: Contrato ausente: rota volunteer:qrcode_generate (POST explícito de geração/envio).
```


### user

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S2-US31141-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / unica | Exibir e enviar cadastro de organização | Passou: asserções satisfeitas | [`test_organization_signup`](../apps/user/tests/integration/test_contas.py#L49); [log L909](evidencias/functional.log#L909) (1 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V01 | CNPJ = 11111111111111 → Erro em cnpj | Passou: asserções satisfeitas | [`test_organization_invalid_v01`](../apps/user/tests/integration/test_contas.py#L299); [log L893](evidencias/functional.log#L893) (2 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V02 | CNPJ = CNPJ de Casa Amiga → Erro em cnpj | Passou: asserções satisfeitas | [`test_organization_invalid_v02`](../apps/user/tests/integration/test_contas.py#L299); [log L895](evidencias/functional.log#L895) (2 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V03 | E-mail = ONG@EXAMPLE.COM → Erro em email | Passou: asserções satisfeitas | [`test_organization_invalid_v03`](../apps/user/tests/integration/test_contas.py#L299); [log L897](evidencias/functional.log#L897) (2 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V04 | Confirmação diferente da senha → Erro em password2 | Passou: asserções satisfeitas | [`test_organization_invalid_v04`](../apps/user/tests/integration/test_contas.py#L299); [log L899](evidencias/functional.log#L899) (2 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V05 | username vazio → Erro em username | Passou: asserções satisfeitas | [`test_organization_invalid_v05`](../apps/user/tests/integration/test_contas.py#L299); [log L901](evidencias/functional.log#L901) (2 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V06 | Senha e confirmação = 123 → Erro de senha | Passou: asserções satisfeitas | [`test_organization_invalid_v06`](../apps/user/tests/integration/test_contas.py#L299); [log L903](evidencias/functional.log#L903) (2 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V07 | CASA armazenada sem máscara (11222333000181); enviar 11.222.333/0001-81 → Erro em cnpj; nenhuma criação parcial | Passou: asserções satisfeitas | [`test_organization_invalid_v07`](../apps/user/tests/integration/test_contas.py#L299); [log L905](evidencias/functional.log#L905) (2 métodos) |
| [SPEC-S2-US31141-validacoes-cadastro](../tests-specs/funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md) / V08 | CASA armazenada com máscara (11.222.333/0001-81); enviar 11222333000181 → Erro em cnpj; nenhuma criação parcial | Passou: asserções satisfeitas | [`test_organization_invalid_v08`](../apps/user/tests/integration/test_contas.py#L299); [log L907](evidencias/functional.log#L907) (2 métodos) |
| [TC-S2-US31116-CA32611](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / unica | Seguir outra conta autenticado | Passou: asserções satisfeitas | [`test_follow`](../apps/user/tests/integration/test_contas.py#L228); [log L861](evidencias/functional.log#L861) (1 métodos) |
| [TC-S2-US31116-CA32612](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / unica | Impedir seguir a própria conta | Passou: asserções satisfeitas | [`test_follow_self_forbidden`](../apps/user/tests/integration/test_contas.py#L236); [log L877](evidencias/functional.log#L877) (2 métodos) |
| [TC-S2-US31116-CA32613](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / unica | Impedir seguimento duplicado | Passou: asserções satisfeitas | [`test_follow_duplicate`](../apps/user/tests/integration/test_contas.py#L245); [log L873](evidencias/functional.log#L873) (2 métodos) |
| [TC-S2-US31116-CA32614](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / unica | Persistir relação de seguimento | Passou: asserções satisfeitas | [`test_follow_persistence`](../apps/user/tests/integration/test_contas.py#L252); [log L875](evidencias/functional.log#L875) (1 métodos) |
| [TC-S2-US31116-CA32615](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / unica | Atualizar interface após seguir | Passou: asserções satisfeitas | [`test_follow_ui_indicator`](../apps/user/tests/integration/test_contas.py#L261); [log L879](evidencias/functional.log#L879) (1 métodos) |
| [SPEC-S2-US31116-acesso-seguimento](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / V01 | Anônimo; POST com alvo válido → 302 para login; sem relação | Passou: asserções satisfeitas | [`test_follow_access_v01`](../apps/user/tests/integration/test_contas.py#L379); [log L863](evidencias/functional.log#L863) (1 métodos) |
| [SPEC-S2-US31116-acesso-seguimento](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / V02 | Clara autenticada; GET na mutação → 405; sem relação | Passou: asserções satisfeitas | [`test_follow_access_v02`](../apps/user/tests/integration/test_contas.py#L379); [log L865](evidencias/functional.log#L865) (1 métodos) |
| [SPEC-S2-US31116-acesso-seguimento](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / V03 | Clara autenticada; POST com alvo inexistente → 404; sem relação | Passou: asserções satisfeitas | [`test_follow_access_v03`](../apps/user/tests/integration/test_contas.py#L379); [log L867](evidencias/functional.log#L867) (1 métodos) |
| [SPEC-S2-US31116-acesso-seguimento](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / V04 | Clara autenticada; POST com alvo válido; CSRF ausente e depois inválido → 403 em cada tentativa; sem relação | Passou: asserções satisfeitas | [`test_follow_access_v04`](../apps/user/tests/integration/test_contas.py#L379); [log L869](evidencias/functional.log#L869) (1 métodos) |
| [SPEC-S2-US31116-acesso-seguimento](../tests-specs/funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md) / V05 | Clara autenticada; POST para conta Casa Amiga inativa → 404; sem relação | Passou: asserções satisfeitas | [`test_follow_access_v05`](../apps/user/tests/integration/test_contas.py#L379); [log L871](evidencias/functional.log#L871) (1 métodos) |

### social

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S2-US31106-edicao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / unica | Editar publicação preservando identidade e criação | Passou: asserções satisfeitas | [`test_edit_and_fallback`](../apps/social/tests/integration/test_posts.py#L112); [log L703](evidencias/functional.log#L703) (1 métodos) |
| [SPEC-S2-US31106-validacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V01 | title somente espaços → Erro em title | Passou: asserções satisfeitas | [`test_edit_invalid_V01`](../apps/social/tests/integration/test_posts.py#L296); [log L719](evidencias/functional.log#L719) (1 métodos) |
| [SPEC-S2-US31106-validacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V02 | content somente espaços → Erro em content | Passou: asserções satisfeitas | [`test_edit_invalid_V02`](../apps/social/tests/integration/test_posts.py#L296); [log L721](evidencias/functional.log#L721) (1 métodos) |
| [SPEC-S2-US31106-validacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V03 | title com 151 caracteres → Erro em title | Passou: asserções satisfeitas | [`test_edit_invalid_V03`](../apps/social/tests/integration/test_posts.py#L296); [log L723](evidencias/functional.log#L723) (1 métodos) |
| [SPEC-S2-US31106-validacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V04 | content com 1001 caracteres → Erro em content | Passou: asserções satisfeitas | [`test_edit_invalid_V04`](../apps/social/tests/integration/test_posts.py#L296); [log L725](evidencias/functional.log#L725) (1 métodos) |
| [SPEC-S2-US31106-validacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V05 | PUT JSON sem title → 400 JSON; erro em title | Passou: asserções satisfeitas | [`test_edit_invalid_V05`](../apps/social/tests/integration/test_posts.py#L296); [log L727](evidencias/functional.log#L727) (1 métodos) |
| [SPEC-S2-US31106-validacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V06 | PUT JSON sem content → 400 JSON; erro em content | Passou: asserções satisfeitas | [`test_edit_invalid_V06`](../apps/social/tests/integration/test_posts.py#L296); [log L729](evidencias/functional.log#L729) (1 métodos) |
| [SPEC-S2-US31106-validacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V07 | PATCH com corpo JSON truncado, lista ou null; executar cada corpo → 400; erro de corpo inválido | Passou: asserções satisfeitas | [`test_edit_invalid_json_lista`](../apps/social/tests/integration/test_posts.py#L296); [log L731](evidencias/functional.log#L731) (3 métodos) |
| [SPEC-S2-US31106-transporte](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V01 | PUT application/json com title/content válidos → 200 JSON; ambos campos substituídos | Passou: asserções satisfeitas | [`test_edit_transport_V01`](../apps/social/tests/integration/test_posts.py#L318); [log L737](evidencias/functional.log#L737) (1 métodos) |
| [SPEC-S2-US31106-transporte](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V02 | PATCH application/json somente title → 200 JSON; content Original preservado | Passou: asserções satisfeitas | [`test_edit_transport_V02`](../apps/social/tests/integration/test_posts.py#L318); [log L739](evidencias/functional.log#L739) (1 métodos) |
| [SPEC-S2-US31106-transporte](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V03 | PATCH application/x-www-form-urlencoded somente content → 200 JSON; title preservado | Passou: asserções satisfeitas | [`test_edit_transport_V03`](../apps/social/tests/integration/test_posts.py#L318); [log L741](evidencias/functional.log#L741) (1 métodos) |
| [SPEC-S2-US31106-transporte](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V04 | POST formulário com _method=PATCH e somente title → 200 JSON; conteúdo preservado pelo middleware | Passou: asserções satisfeitas | [`test_edit_transport_V04`](../apps/social/tests/integration/test_posts.py#L318); [log L743](evidencias/functional.log#L743) (1 métodos) |
| [SPEC-S2-US31106-autorizacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V01 | CLARA; GET JSON no post de CASA → 403/error com mensagem de permissão | Passou: asserções satisfeitas | [`test_edit_auth_V01`](../apps/social/tests/integration/test_posts.py#L346); [log L705](evidencias/functional.log#L705) (1 métodos) |
| [SPEC-S2-US31106-autorizacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V02 | CLARA; POST no post de CASA → 403; preservado | Passou: asserções satisfeitas | [`test_edit_auth_V02`](../apps/social/tests/integration/test_posts.py#L346); [log L707](evidencias/functional.log#L707) (1 métodos) |
| [SPEC-S2-US31106-autorizacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V03 | CLARA; PUT JSON válido no post de CASA → 403; preservado | Passou: asserções satisfeitas | [`test_edit_auth_V03`](../apps/social/tests/integration/test_posts.py#L346); [log L709](evidencias/functional.log#L709) (1 métodos) |
| [SPEC-S2-US31106-autorizacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V04 | CLARA; PATCH JSON válido no post de CASA → 403; preservado | Passou: asserções satisfeitas | [`test_edit_auth_V04`](../apps/social/tests/integration/test_posts.py#L346); [log L711](evidencias/functional.log#L711) (1 métodos) |
| [SPEC-S2-US31106-autorizacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V05 | CASA; editar próprio post arquivado → 404; preservado | Passou: asserções satisfeitas | [`test_edit_auth_V05`](../apps/social/tests/integration/test_posts.py#L346); [log L713](evidencias/functional.log#L713) (1 métodos) |
| [SPEC-S2-US31106-autorizacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V06 | Anônimo; mutação em post ativo → 302 para login; preservado | Passou: asserções satisfeitas | [`test_edit_auth_V06`](../apps/social/tests/integration/test_posts.py#L346); [log L715](evidencias/functional.log#L715) (1 métodos) |
| [SPEC-S2-US31106-autorizacao](../tests-specs/funcionais/sprint-2/feature-30954-alteracao-de-post.md) / V07 | CASA; PATCH sem CSRF válido com verificações ativadas → 403; preservado | Passou: asserções satisfeitas | [`test_edit_auth_V07`](../apps/social/tests/integration/test_posts.py#L346); [log L717](evidencias/functional.log#L717) (1 métodos) |
| [TC-S2-US31107-arquivar-restaurar](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / unica | Arquivar e restaurar preservando relações | Passou: asserções satisfeitas | [`test_archive_and_restore_relations`](../apps/social/tests/integration/test_posts.py#L132); [log L585](evidencias/functional.log#L585) (1 métodos) |
| [SPEC-S2-US31107-protecao](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V01 | CLARA; action=archive e depois restore, separadamente → 403 nas duas tentativas | Passou: asserções satisfeitas | [`test_archive_protection_V01_archive`](../apps/social/tests/integration/test_posts.py#L378); [log L587](evidencias/functional.log#L587) (2 métodos) |
| [SPEC-S2-US31107-protecao](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V02 | CASA; GET na mutação → 405 | Passou: asserções satisfeitas | [`test_archive_protection_V02`](../apps/social/tests/integration/test_posts.py#L378); [log L591](evidencias/functional.log#L591) (1 métodos) |
| [SPEC-S2-US31107-protecao](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V03 | CASA; action ausente/inválida → 400 | Passou: asserções satisfeitas | [`test_archive_protection_V03_ausente`](../apps/social/tests/integration/test_posts.py#L378); [log L593](evidencias/functional.log#L593) (2 métodos) |
| [SPEC-S2-US31107-protecao](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V04 | Anônimo; POST válido → 302 para login | Passou: asserções satisfeitas | [`test_archive_protection_V04`](../apps/social/tests/integration/test_posts.py#L378); [log L597](evidencias/functional.log#L597) (1 métodos) |
| [SPEC-S2-US31107-protecao](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V05 | CASA; POST sem CSRF válido → 403 | Passou: asserções satisfeitas | [`test_archive_protection_V05`](../apps/social/tests/integration/test_posts.py#L378); [log L599](evidencias/functional.log#L599) (1 métodos) |
| [SPEC-S2-US31107-interacoes](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V01 | PATCH edição válida → 404 | Passou: asserções satisfeitas | [`test_archived_edit`](../apps/social/tests/integration/test_posts.py#L404); [log L605](evidencias/functional.log#L605) (1 métodos) |
| [SPEC-S2-US31107-interacoes](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V02 | POST action=like e depois unlike, separadamente → 404 em cada tentativa | Passou: asserções satisfeitas | [`test_archived_like`](../apps/social/tests/integration/test_posts.py#L404); [log L607](evidencias/functional.log#L607) (2 métodos) |
| [SPEC-S2-US31107-interacoes](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V03 | POST comentário válido → 404 | Passou: asserções satisfeitas | [`test_archived_comment`](../apps/social/tests/integration/test_posts.py#L404); [log L601](evidencias/functional.log#L601) (1 métodos) |
| [SPEC-S2-US31107-interacoes](../tests-specs/funcionais/sprint-2/feature-30962-arquivacao-de-post.md) / V04 | DELETE comentário existente → 404 | Passou: asserções satisfeitas | [`test_archived_delete`](../apps/social/tests/integration/test_posts.py#L404); [log L603](evidencias/functional.log#L603) (1 métodos) |
| [TC-S2-US31105-isolamento-ordem](../tests-specs/funcionais/sprint-2/feature-30971-consulta-de-post-por-usuario.md) / unica | Listar publicações ativas da conta selecionada | Passou: asserções satisfeitas | [`test_user_posts_scope`](../apps/social/tests/integration/test_posts.py#L159); [log L797](evidencias/functional.log#L797) (1 métodos) |
| [SPEC-S2-US31105-paginacao](../tests-specs/funcionais/sprint-2/feature-30971-consulta-de-post-por-usuario.md) / V01 | page=1 → 20 mais recentes, posições 22 a 03 | Passou: asserções satisfeitas | [`test_user_page_1`](../apps/social/tests/integration/test_posts.py#L428); [log L793](evidencias/functional.log#L793) (1 métodos) |
| [SPEC-S2-US31105-paginacao](../tests-specs/funcionais/sprint-2/feature-30971-consulta-de-post-por-usuario.md) / V02 | page=2 → 2 mais antigos, posições 02 e 01 | Passou: asserções satisfeitas | [`test_user_page_2`](../apps/social/tests/integration/test_posts.py#L428); [log L795](evidencias/functional.log#L795) (1 métodos) |
| [SPEC-S2-US31105-vazio-acesso](../tests-specs/funcionais/sprint-2/feature-30971-consulta-de-post-por-usuario.md) / V01 | Autenticado; CASA sem posts ativos → 200; identidade de CASA e mensagem de lista vazia | Passou: asserções satisfeitas | [`test_user_read_V01`](../apps/social/tests/integration/test_posts.py#L446); [log L799](evidencias/functional.log#L799) (1 métodos) |
| [SPEC-S2-US31105-vazio-acesso](../tests-specs/funcionais/sprint-2/feature-30971-consulta-de-post-por-usuario.md) / V02 | Autenticado; conta inexistente → 404 | Passou: asserções satisfeitas | [`test_user_read_V02`](../apps/social/tests/integration/test_posts.py#L446); [log L801](evidencias/functional.log#L801) (1 métodos) |
| [SPEC-S2-US31105-vazio-acesso](../tests-specs/funcionais/sprint-2/feature-30971-consulta-de-post-por-usuario.md) / V03 | Autenticado; conta inativa → 404 | Passou: asserções satisfeitas | [`test_user_read_V03`](../apps/social/tests/integration/test_posts.py#L446); [log L803](evidencias/functional.log#L803) (1 métodos) |
| [SPEC-S2-US31105-vazio-acesso](../tests-specs/funcionais/sprint-2/feature-30971-consulta-de-post-por-usuario.md) / V04 | Anônimo; conta ativa → 302 para login | Passou: asserções satisfeitas | [`test_user_read_V04`](../apps/social/tests/integration/test_posts.py#L446); [log L805](evidencias/functional.log#L805) (1 métodos) |
| [SPEC-S2-US31112-exclusao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V01 | CLARA, autora do comentário → Exclusão permitida | Passou: asserções satisfeitas | [`test_comment_delete_author`](../apps/social/tests/integration/test_posts.py#L587); [log L623](evidencias/functional.log#L623) (1 métodos) |
| [SPEC-S2-US31112-exclusao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V02 | CASA, autora do post → Exclusão permitida | Passou: asserções satisfeitas | [`test_comment_delete_post_author`](../apps/social/tests/integration/test_posts.py#L587); [log L625](evidencias/functional.log#L625) (1 métodos) |
| [SPEC-S2-US31112-protecao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V01 | JOAO; DELETE comentário de Clara no post de Casa → 403 | Passou: asserções satisfeitas | [`test_delete_comment_protection_V01`](../apps/social/tests/integration/test_posts.py#L614); [log L681](evidencias/functional.log#L681) (1 métodos) |
| [SPEC-S2-US31112-protecao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V02 | Autor; GET na mutação → 405 | Passou: asserções satisfeitas | [`test_delete_comment_protection_V02`](../apps/social/tests/integration/test_posts.py#L614); [log L683](evidencias/functional.log#L683) (1 métodos) |
| [SPEC-S2-US31112-protecao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V03 | Anônimo; POST ou DELETE, separadamente → 302 para login | Passou: asserções satisfeitas | [`test_delete_comment_protection_V03_delete`](../apps/social/tests/integration/test_posts.py#L614); [log L685](evidencias/functional.log#L685) (2 métodos) |
| [SPEC-S2-US31112-protecao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V04 | Autor; comentário em post arquivado → 404 | Passou: asserções satisfeitas | [`test_delete_comment_protection_V04`](../apps/social/tests/integration/test_posts.py#L614); [log L689](evidencias/functional.log#L689) (1 métodos) |
| [SPEC-S2-US31112-protecao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V05 | Autor; comentário inexistente → 404 | Passou: asserções satisfeitas | [`test_delete_comment_protection_V05`](../apps/social/tests/integration/test_posts.py#L614); [log L691](evidencias/functional.log#L691) (1 métodos) |
| [SPEC-S2-US31112-protecao](../tests-specs/funcionais/sprint-2/feature-30976-exclusao-de-comentario.md) / V06 | Autor; DELETE sem CSRF válido → 403 | Passou: asserções satisfeitas | [`test_delete_comment_protection_V06`](../apps/social/tests/integration/test_posts.py#L614); [log L693](evidencias/functional.log#L693) (1 métodos) |
| [TC-S2-US31110-listagem](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / unica | Exibir comentários do post com conteúdo seguro e contagem correta | Passou: asserções satisfeitas | [`test_comments_scope_escaping_count`](../apps/social/tests/integration/test_posts.py#L171); [log L663](evidencias/functional.log#L663) (1 métodos) |
| [SPEC-S2-US31110-paginacao-contexto](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / V01 | page=1 → 20 comentários ativos mais antigos | Passou: asserções satisfeitas | [`test_comments_page1`](../apps/social/tests/integration/test_posts.py#L490); [log L651](evidencias/functional.log#L651) (1 métodos) |
| [SPEC-S2-US31110-paginacao-contexto](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / V02 | page=2 → 2 ativos mais recentes; ancestral do último aparece como contexto | Passou: asserções satisfeitas | [`test_comments_page2`](../apps/social/tests/integration/test_posts.py#L490); [log L653](evidencias/functional.log#L653) (1 métodos) |
| [SPEC-S2-US31110-paginacao-contexto](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / V03 | Excluir o primeiro comentário e consultar page=2 mantendo sua resposta ativa → Texto do pai removido; marcador/contexto preserva a conversa; total ativo 21 | Passou: asserções satisfeitas | [`test_comments_deleted_context`](../apps/social/tests/integration/test_posts.py#L490); [log L649](evidencias/functional.log#L649) (1 métodos) |
| [SPEC-S2-US31110-acesso-vazio](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / V01 | Autenticado; post ativo sem comentários → 200; count=0 e estado vazio | Passou: asserções satisfeitas | [`test_comments_read_V01`](../apps/social/tests/integration/test_posts.py#L446); [log L655](evidencias/functional.log#L655) (1 métodos) |
| [SPEC-S2-US31110-acesso-vazio](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / V02 | Anônimo; post ativo → 302 para login | Passou: asserções satisfeitas | [`test_comments_read_V02`](../apps/social/tests/integration/test_posts.py#L446); [log L657](evidencias/functional.log#L657) (1 métodos) |
| [SPEC-S2-US31110-acesso-vazio](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / V03 | Autenticado; post inexistente → 404 | Passou: asserções satisfeitas | [`test_comments_read_V03`](../apps/social/tests/integration/test_posts.py#L446); [log L659](evidencias/functional.log#L659) (1 métodos) |
| [SPEC-S2-US31110-acesso-vazio](../tests-specs/funcionais/sprint-2/feature-30978-consulta-de-comentario.md) / V04 | CLARA; post arquivado de CASA → 404 | Passou: asserções satisfeitas | [`test_comments_read_V04`](../apps/social/tests/integration/test_posts.py#L446); [log L661](evidencias/functional.log#L661) (1 métodos) |
| [TC-S2-US31115-comentar-responder](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / unica | Criar comentário e respostas com autor da sessão | Passou: asserções satisfeitas | [`test_comment_nested_identity`](../apps/social/tests/integration/test_posts.py#L193); [log L641](evidencias/functional.log#L641) (1 métodos) |
| [SPEC-S2-US31115-validacao](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V01 | content vazio → 400; erro em content | Passou: asserções satisfeitas | [`test_comment_invalid_content_V01`](../apps/social/tests/integration/test_posts.py#L521); [log L631](evidencias/functional.log#L631) (1 métodos) |
| [SPEC-S2-US31115-validacao](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V02 | content somente espaços → 400; erro em content | Passou: asserções satisfeitas | [`test_comment_invalid_content_V02`](../apps/social/tests/integration/test_posts.py#L521); [log L633](evidencias/functional.log#L633) (1 métodos) |
| [SPEC-S2-US31115-validacao](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V03 | content com 1001 caracteres → 400; erro em content | Passou: asserções satisfeitas | [`test_comment_invalid_content_V03`](../apps/social/tests/integration/test_posts.py#L521); [log L635](evidencias/functional.log#L635) (1 métodos) |
| [SPEC-S2-US31115-validacao](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V04 | parent_id pertence a outro post → 404 | Passou: asserções satisfeitas | [`test_comment_foreign_parent`](../apps/social/tests/integration/test_posts.py#L521); [log L629](evidencias/functional.log#L629) (1 métodos) |
| [SPEC-S2-US31115-validacao](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V05 | parent_id aponta comentário excluído → 404 | Passou: asserções satisfeitas | [`test_comment_deleted_parent`](../apps/social/tests/integration/test_posts.py#L521); [log L627](evidencias/functional.log#L627) (1 métodos) |
| [SPEC-S2-US31115-validacao](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V06 | parent_id inválido: texto, negativo ou dígito não ASCII; executar separadamente → 400 | Passou: asserções satisfeitas | [`test_comment_parent_negativo`](../apps/social/tests/integration/test_posts.py#L521); [log L643](evidencias/functional.log#L643) (3 métodos) |
| [SPEC-S2-US31115-acesso-limites](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V01 | Texto com 1 caractere → 201 JSON; comentário criado | Passou: asserções satisfeitas | [`test_comment_min`](../apps/social/tests/integration/test_posts.py#L548); [log L639](evidencias/functional.log#L639) (1 métodos) |
| [SPEC-S2-US31115-acesso-limites](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V02 | Texto com exatamente 1000 caracteres → 201 JSON; comentário criado | Passou: asserções satisfeitas | [`test_comment_max`](../apps/social/tests/integration/test_posts.py#L548); [log L637](evidencias/functional.log#L637) (1 métodos) |
| [SPEC-S2-US31115-acesso-limites](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V03 | Anônimo; POST válido → 302 para login | Passou: asserções satisfeitas | [`test_comment_access_anonymous`](../apps/social/tests/integration/test_posts.py#L561); [log L613](evidencias/functional.log#L613) (1 métodos) |
| [SPEC-S2-US31115-acesso-limites](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V04 | Autenticado; post arquivado → 404 | Passou: asserções satisfeitas | [`test_comment_access_archived`](../apps/social/tests/integration/test_posts.py#L561); [log L615](evidencias/functional.log#L615) (1 métodos) |
| [SPEC-S2-US31115-acesso-limites](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V05 | Autenticado; post inexistente → 404 | Passou: asserções satisfeitas | [`test_comment_access_missing`](../apps/social/tests/integration/test_posts.py#L561); [log L621](evidencias/functional.log#L621) (1 métodos) |
| [SPEC-S2-US31115-acesso-limites](../tests-specs/funcionais/sprint-2/feature-30981-cadastro-de-comentario-em-comentario.md) / V06 | Autenticado; CSRF ausente/inválido com enforce_csrf_checks=True → 403 | Passou: asserções satisfeitas | [`test_comment_access_csrf_invalid`](../apps/social/tests/integration/test_posts.py#L561); [log L617](evidencias/functional.log#L617) (2 métodos) |
| [TC-S2-US32634-CA32643](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / unica | Curtir post como usuário autenticado | Passou: asserções satisfeitas | [`test_like`](../apps/social/tests/integration/test_posts.py#L213); [log L751](evidencias/functional.log#L751) (1 métodos) |
| [TC-S2-US32634-CA32644](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / unica | Remover curtida ao acionar novamente | Passou: asserções satisfeitas | [`test_unlike`](../apps/social/tests/integration/test_posts.py#L222); [log L791](evidencias/functional.log#L791) (1 métodos) |
| [TC-S2-US32634-CA32645](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / unica | Manter no máximo uma curtida por usuário e post | Passou: asserções satisfeitas | [`test_like_idempotence`](../apps/social/tests/integration/test_posts.py#L233); [log L773](evidencias/functional.log#L773) (1 métodos) |
| [SPEC-S2-US32634-CA32646](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V01 | Clara ainda não curtiu; curtir → Botão ativo; total 3 | Passou: asserções satisfeitas | [`test_like_count_add`](../apps/social/tests/integration/test_posts.py#L647); [log L769](evidencias/functional.log#L769) (1 métodos) |
| [SPEC-S2-US32634-CA32646](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V02 | Clara já curtiu (total inicial 3); descurtir → Botão inativo; total 2 | Passou: asserções satisfeitas | [`test_like_count_remove`](../apps/social/tests/integration/test_posts.py#L647); [log L771](evidencias/functional.log#L771) (1 métodos) |
| [SPEC-S2-US32634-acesso-curtida](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V01 | Anônimo; POST em post válido; action=like válido → 302 para login; total inalterado | Passou: asserções satisfeitas | [`test_like_access_V01`](../apps/social/tests/integration/test_posts.py#L666); [log L753](evidencias/functional.log#L753) (1 métodos) |
| [SPEC-S2-US32634-acesso-curtida](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V02 | Clara autenticada; GET na mutação → 405; total inalterado | Passou: asserções satisfeitas | [`test_like_access_V02`](../apps/social/tests/integration/test_posts.py#L666); [log L755](evidencias/functional.log#L755) (1 métodos) |
| [SPEC-S2-US32634-acesso-curtida](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V03 | Clara autenticada; POST em post inexistente; action=like válido → 404; sem relação | Passou: asserções satisfeitas | [`test_like_access_V03`](../apps/social/tests/integration/test_posts.py#L666); [log L757](evidencias/functional.log#L757) (1 métodos) |
| [SPEC-S2-US32634-acesso-curtida](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V04 | Clara autenticada; POST em post válido; CSRF ausente e depois inválido; action=like válido → 403 em cada tentativa; total e relação inalterados | Passou: asserções satisfeitas | [`test_like_access_V04_ausente`](../apps/social/tests/integration/test_posts.py#L666); [log L759](evidencias/functional.log#L759) (2 métodos) |
| [SPEC-S2-US32634-acesso-curtida](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V05 | Clara autenticada; post ativo; action ausente ou diferente de like/unlike → 400; total e vínculos inalterados | Passou: asserções satisfeitas | [`test_like_access_V05_ausente`](../apps/social/tests/integration/test_posts.py#L666); [log L763](evidencias/functional.log#L763) (2 métodos) |
| [SPEC-S2-US32634-acesso-curtida](../tests-specs/funcionais/sprint-2/feature-32630-curtida-em-post.md) / V06 | Clara autenticada; post arquivado; action=like válido → 404; total e vínculos inalterados | Passou: asserções satisfeitas | [`test_like_access_V06`](../apps/social/tests/integration/test_posts.py#L666); [log L767](evidencias/functional.log#L767) (1 métodos) |
## Cancelamento e listagem de inscrições: evidência atual

O app `volunteer` possui nove testes de `CancelamentoTests`. Eles verificam exclusão somente da inscrição própria, preservação do outro inscrito, redirecionamento para Minhas inscrições, mensagem de sucesso, ausência de inscrição, IDs forjados, repetição, evento inexistente, autenticação, perfil e CSRF. Todos passaram nesta rodada. Os cinco testes de listagem também passaram, incluindo paginação de 11 inscrições em páginas de 10 e isolamento dos dados.

```text
test_anonimo_nao_consegue_cancelar_inscricao ... Passou
test_cancelar_apenas_inscricao_propria_e_voltar_para_listagem ... Passou
test_evento_inexistente_retorna_404_e_preserva_inscricoes ... Passou
test_exigir_post_e_csrf_com_controle_positivo ... Passou
test_id_de_inscricao_forjado_nao_remove_inscricao_alheia ... Passou
test_nao_inscrito_recebe_aviso_e_volta_para_listagem ... Passou
test_organizacao_nao_consegue_cancelar_inscricao ... Passou
test_repetir_cancelamento_nao_remove_outros_vinculos ... Passou
test_usuario_sem_inscricao_nao_pode_cancelar_vinculo_de_outro ... Passou
test_anonimo_precisa_autenticar_para_ver_inscricoes ... Passou
test_informar_ausencia_de_inscricoes ... Passou
test_listar_apenas_inscricoes_do_usuario_autenticado ... Passou
test_paginar_dez_inscricoes_por_pagina_sem_expor_outro_usuario ... Passou
test_parametros_forjados_nao_expoem_inscricoes_de_outro_usuario ... Passou
```

O teste principal confirma 302 para `volunteer:mySubscriptions`, ausência da inscrição de Clara, permanência da inscrição de João e restauração da vaga. A confirmação visual e sua desistência dependem de JavaScript e não são executadas pelo Client.

## Referência sem sprint: consulta de curtidas

A US #32648 permanece sem sprint atribuída. Os oito itens HTTP especificados passaram no app `social`. Não entram no total alocado da Sprint 2.

## Evidência visual anterior preservada

Captura anterior do layout em 320 px, no mesmo commit da aplicação. Não foi refeita e não comprova teste de CSS na execução funcional atual.

![Layout em 320 px na execução visual anterior](evidencias/layout-320.png)

## Limites da execução atual

Confirmações visuais, cancelamento de diálogos, JavaScript dos contadores, seletor nativo de data, carregamento de CSS, responsividade, câmera e leitura visual de QRCode não são executados pelo Client. Esses requisitos ficam sem nova validação visual; não são convertidos em Passou por inspeção de HTML.

Os casos exclusivamente visuais/jornadas abaixo não foram executados na suíte atual. Não representam bloqueio do ambiente: a automação de navegador foi retirada do escopo solicitado. As verificações HTTP complementares permanecem na tabela anterior.

| Caso | Variações sem execução atual |
| --- | --- |
| SPEC-S2-BUG33369-listagem-responsiva | V01, V02, V03 |
| TC-S2-US31106-cancelar | unica |
| TC-S2-US31112-cancelar | unica |
| SPEC-S2-US32209-CA32207 | V01, V02 |
| SPEC-S2-US32622-camera-invalidos | V01, V02, V03 |
| TC-S2-US32680-erro-gerador | unica |
| TC-S2-JOR-01-gestao-evento | unica |
| TC-S2-JOR-02-inscricao-cancelamento | unica |
| TC-S2-JOR-03-qrcode-presenca | unica |
| TC-S2-JOR-04-ciclo-social | unica |

## Reprodução e evidência bruta

```bash
.venv/bin/python manage.py test apps --tag=functional --verbosity 2
```

[Log funcional completo](evidencias/functional.log), [execução conjunta](evidencias/todos.log) e [comandos por app](../apps/core/tests/README.md). Os códigos de saída indicam falha enquanto os desvios da aplicação persistirem. Nenhum ticket foi criado no OpenProject.
