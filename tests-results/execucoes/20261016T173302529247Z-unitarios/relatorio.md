# Execução 20261016T173302529247Z-unitarios

**Tipo:** testes unitários. **Escopo:** regressão da baseline atual; não representa execução dos casos funcionais das sprints.

**Baseline:** `b005e0a230b3b82ab9dab2562dce970b3ad41312` com alterações locais registradas em resultados.json.

**Ambiente:** Python 3.14.7; Django 6.1.1; SQLite de teste em memória; `Linux-7.2.9-2-cachyos-x86_64-with-glibc2.44`.

**Início/fim UTC:** 2026-10-16T17:33:02.529247+00:00 / 2026-10-16T17:33:58.921945+00:00. **Duração:** 56.3927s.

**Comando:** `/home/arthur/dev/voluntree/.venv/bin/python tests-results/executar_unitarios.py`. **Código de saída:** 1.

| Status | Métodos |
| --- | ---: |
| Passou | 39 |
| Falhou | 8 |
| Bloqueado | 6 |
| Não executado | 0 |

**Total:** 53 métodos; aprovação: 73.58% do total inventariado nesta execução.

| Módulo | Total | Passou | Falhou | Bloqueado | Não executado |
| --- | ---: | ---: | ---: | ---: | ---: |
| apps.core | 5 | 4 | 1 | 0 | 0 |
| apps.organization | 28 | 16 | 6 | 6 | 0 |
| apps.social | 8 | 8 | 0 | 0 | 0 |
| apps.user | 11 | 11 | 0 | 0 | 0 |
| apps.volunteer | 1 | 0 | 1 | 0 | 0 |

**Eventos do unittest:** 8 falhas e 8 erros. Subtestes podem gerar vários eventos para um único método; esses eventos não são somados ao total de métodos.

**Suíte unitária:** REPROVADA. **Build:** NÃO AVALIADA — aceitação funcional e MTP pendentes.

**Aceitação e confirmação:** casos funcionais não executados por este comando. Nenhum bug/melhoria foi publicado no OpenProject; quantidades abertas/fechadas no sistema externo não foram consultadas. Para confirmação de correções, informar os IDs reais e executar novo ciclo.

**Evidências:** [log completo](execucao.log), [casos por método](resultados.csv), [metadados e detalhes](resultados.json), [análise dos problemas](analise.md).

| Método com problema | Status | Categoria |
| --- | --- | --- |
| `apps.core.tests.ProfileNavigationTests.test_navigation_matches_profile_on_shared_pages` | Falhou | Falha/erro em subteste |
| `apps.organization.tests.EventDeleteTests.test_delete_confirmation_with_participants_requires_checkbox` | Falhou | Erro de execução |
| `apps.organization.tests.EventDeleteTests.test_organizer_can_delete_event_from_confirmation` | Falhou | Falha de asserção |
| `apps.organization.tests.EventDetailsTests.test_event_details_allows_organization_to_edit_and_delete` | Bloqueado | Erro de preparação |
| `apps.organization.tests.EventDetailsTests.test_event_details_allows_return_to_event_list` | Bloqueado | Erro de preparação |
| `apps.organization.tests.EventDetailsTests.test_event_details_displays_complete_information_and_availability` | Bloqueado | Erro de preparação |
| `apps.organization.tests.EventDetailsTests.test_event_not_found_returns_404` | Bloqueado | Erro de preparação |
| `apps.organization.tests.EventDetailsTests.test_finished_event_is_identified_as_closed` | Bloqueado | Erro de preparação |
| `apps.organization.tests.EventDetailsTests.test_participant_cannot_be_added_twice_to_same_event` | Bloqueado | Erro de preparação |
| `apps.organization.tests.EventFormTests.test_event_form_contains_expected_fields_and_hidden_continue_editing` | Falhou | Falha de asserção |
| `apps.organization.tests.EventListTests.test_event_list_displays_active_events_with_basic_information` | Falhou | Falha de asserção |
| `apps.organization.tests.EventSaveTests.test_create_event_save_and_continue_redirects_to_create_screen` | Falhou | Falha de asserção |
| `apps.organization.tests.EventSaveTests.test_create_event_save_and_exit_redirects_to_my_events` | Falhou | Falha de asserção |
| `apps.volunteer.tests.unit.subscriptionTestCase.SubscriptionTestCase.test_volunteer_subscribe_event` | Falhou | Erro de execução |
