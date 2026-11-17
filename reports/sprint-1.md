# Relatório funcional - Sprint 1

> **Atualização de 22/10/2026:** os testes HTTP detalhados citados abaixo foram retirados da suíte, que passou a ter só unitários e um teste funcional por feature. Os links apontam para o código no commit `efe9a17`, o mesmo desta execução. Os resultados e as linhas de log continuam sendo da execução de 21/10.

**Execução atual:** 21/10/2026, America/Fortaleza. **Baseline da aplicação:** `ba85bf88498f7aa6a69a8d345adbff12a840dbef`. **Organização:** por app, pastas `unit` e `functional`, runner padrão do Django.

**Ambiente:** Python 3.14.7, Django 6.1.1, SQLite temporário e e-mail locmem. T0 funcional: 14/05/2030 09:00 -03:00. Não há dependência de navegador na suíte atual.

## Resultado e escopo

São 63 casos nas specs desta sprint. Os 81 itens previstos para HTTP têm métodos correspondentes: **74 Passou e 7 Falhou**. Não houve bloqueios de ambiente ou itens HTTP sem execução. Quando várias rotas, verbos ou verificações cobrem a mesma variação, qualquer falha torna essa variação Falhou.

As verificações HTTP desta sprint correspondem a 94 métodos, incluindo componentes persistentes do plano anterior que agora pertencem a `functional`. Regressões sem ID de spec e verificações adicionais estão no [consolidado por app](README.md); não são atribuídas artificialmente a uma sprint.

### Métodos identificados desta sprint por app

| App | Testes | Passou | Falhou |
| --- | ---: | ---: | ---: |
| core | 1 | 1 | 0 |
| organization | 30 | 25 | 5 |
| volunteer | 4 | 3 | 1 |
| user | 42 | 40 | 2 |
| social | 17 | 17 | 0 |

**Parecer:** há falhas em relação aos contratos aprovados. A execução não comprova conclusão integral da sprint. Não foi fornecido MTP com limiares formais de aprovação.

## Casos e evidências por app

A tabela apresenta o resultado da verificação funcional HTTP, não aprovação automática de todos os critérios visuais da feature. O link da spec contém as pré-condições e o esperado; os métodos e os logs mostram a verificação executada. As rotas e métodos expandidos aparecem individualmente no log.


### core

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S1-US31146-CA31212](../tests-specs/funcionais/sprint-1/feature-31144-criacao-de-projeto-django.md) / unica | Inicializar o projeto Django | Passou: asserções satisfeitas | [`test_project_smoke`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/core/tests/functional/test_geral.py#L75); [log L284](evidencias/functional.log#L284) (1 métodos) |

### organization

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S1-US31125-CA31563](../tests-specs/funcionais/sprint-1/feature-30538-listagem-dos-eventos.md) / unica | Listar somente eventos ativos | AssertionError: Element counts were not equal: | [`test_listar_somente_futuros_e_em_andamento`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L811); [log L485](evidencias/functional.log#L485) (1 métodos) |
| [TC-S1-US31125-CA31564](../tests-specs/funcionais/sprint-1/feature-30538-listagem-dos-eventos.md) / unica | Exibir informações básicas do evento | AssertionError: 'Casa Amiga' not found in '<article class="event-card grid min-w-0 gap-3 rounded-xl border border-slate-200 bg-white p-3 shadow-sm sm:px-4">\n            <div class="event-card-summary min-w-0"> | [`test_mostrar_nome_data_local_e_organizacao`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L815); [log L487](evidencias/functional.log#L487) (1 métodos) |
| [TC-S1-US31125-CA31565](../tests-specs/funcionais/sprint-1/feature-30538-listagem-dos-eventos.md) / unica | Acessar os detalhes pela listagem | Passou: asserções satisfeitas | [`test_abrir_detalhes_do_evento_listado`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L819); [log L463](evidencias/functional.log#L463) (1 métodos) |
| [TC-S1-US31125-CA31566](../tests-specs/funcionais/sprint-1/feature-30538-listagem-dos-eventos.md) / unica | Informar listagem de eventos vazia | Passou: asserções satisfeitas | [`test_informar_listagem_vazia`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L823); [log L483](evidencias/functional.log#L483) (1 métodos) |
| [TC-S1-US31124-CA31604](../tests-specs/funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md) / unica | Exibir informações completas do evento | Passou: asserções satisfeitas | [`test_mostrar_informacoes_completas`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L539); [log L349](evidencias/functional.log#L349) (1 métodos) |
| [SPEC-S1-US31124-CA31606](../tests-specs/funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md) / V01 | Evento futuro; 10 vagas; 2 inscritos → 8 vagas disponíveis; inscrições abertas | Passou: asserções satisfeitas | [`test_mostrar_disponibilidade_com_vagas`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L527); [log L343](evidencias/functional.log#L343) (2 métodos) |
| [SPEC-S1-US31124-CA31606](../tests-specs/funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md) / V02 | Evento futuro; 2 vagas; 2 inscritos → 0 vagas; indisponível para novas inscrições | Passou: asserções satisfeitas | [`test_mostrar_disponibilidade_sem_vagas`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L531); [log L347](evidencias/functional.log#L347) (2 métodos) |
| [SPEC-S1-US31124-CA31606](../tests-specs/funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md) / V03 | Evento encerrado → Evento identificado como encerrado; inscrições não abertas | Passou: asserções satisfeitas | [`test_mostrar_disponibilidade_encerrado`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L535); [log L345](evidencias/functional.log#L345) (1 métodos) |
| [TC-S1-US31124-CA31607](../tests-specs/funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md) / unica | Informar evento não encontrado | Passou: asserções satisfeitas | [`test_retornar_404_para_evento_inexistente`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L543); [log L351](evidencias/functional.log#L351) (1 métodos) |
| [TC-S1-US31124-CA31608](../tests-specs/funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md) / unica | Retornar dos detalhes à listagem | Passou: asserções satisfeitas | [`test_voltar_para_listagem`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L547); [log L353](evidencias/functional.log#L353) (1 métodos) |
| [TC-S1-US32113-CA32130](../tests-specs/funcionais/sprint-1/feature-30577-cadastro-de-evento.md) / unica | Salvar novo evento e sair para Meus eventos | AssertionError: '/event/novo-mutirao/details/' != '/event/list/my' | [`test_salvar_e_sair_para_meus_eventos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L850); [log L341](evidencias/functional.log#L341) (1 métodos) |
| [TC-S1-US32113-data-passada](../tests-specs/funcionais/sprint-1/feature-30577-cadastro-de-evento.md) / unica | Rejeitar evento com data passada | Passou: asserções satisfeitas | [`test_recusar_data_passada_sem_persistir`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L854); [log L337](evidencias/functional.log#L337) (2 métodos) |
| [TC-S1-US31133-CA32216](../tests-specs/funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md) / unica | Listar somente os eventos da organização autenticada | Passou: asserções satisfeitas | [`test_isolar_eventos_da_organizacao_autenticada`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L925); [log L543](evidencias/functional.log#L543) (1 métodos) |
| [TC-S1-US31133-CA32217](../tests-specs/funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md) / unica | Exibir informações básicas do evento | AssertionError: 'Casa Amiga' not found in '<article class="event-card grid min-w-0 gap-3 rounded-xl border border-slate-200 bg-white p-3 shadow-sm sm:px-4">\n            <div class="event-card-summary min-w-0"> | [`test_mostrar_nome_data_local_e_organizacao`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L929); [log L545](evidencias/functional.log#L545) (1 métodos) |
| [TC-S1-US31133-CA32218](../tests-specs/funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md) / unica | Acessar os detalhes pela listagem | Passou: asserções satisfeitas | [`test_abrir_detalhes_do_evento_proprio`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L933); [log L527](evidencias/functional.log#L527) (1 métodos) |
| [TC-S1-US31133-CA32219](../tests-specs/funcionais/sprint-1/feature-30579-consulta-dos-meus-eventos.md) / unica | Informar listagem de eventos vazia | Passou: asserções satisfeitas | [`test_informar_listagem_vazia`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L937); [log L541](evidencias/functional.log#L541) (1 métodos) |
| [TC-S1-US31241-CA31198](../tests-specs/funcionais/sprint-1/feature-30581-exclusao-de-evento.md) / unica | GET de confirmação e exclusão autenticada; modal requer avaliação visual | Passou no HTTP; apresentação em modal não executada nesta rodada | [`test_abrir_confirmacao_sem_remover_e_confirmar_exclusao`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L570); [log L447](evidencias/functional.log#L447) (1 métodos) |
| [SPEC-S1-US31241-CA31199](../tests-specs/funcionais/sprint-1/feature-30581-exclusao-de-evento.md) / V01 | Evento sem inscritos → Informar 0; permitir confirmação | Passou: asserções satisfeitas | [`test_informar_total_de_inscritos_sem_inscritos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L554); [log L459](evidencias/functional.log#L459) (1 métodos) |
| [SPEC-S1-US31241-CA31199](../tests-specs/funcionais/sprint-1/feature-30581-exclusao-de-evento.md) / V02 | Evento com Clara inscrita → Informar 1; impedir exclusão | Passou: asserções satisfeitas | [`test_informar_total_de_inscritos_com_inscritos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L558); [log L457](evidencias/functional.log#L457) (1 métodos) |
| [TC-S1-US31241-CA31239](../tests-specs/funcionais/sprint-1/feature-30581-exclusao-de-evento.md) / unica | Excluir evento a partir de Meus eventos | Passou: asserções satisfeitas | [`test_excluir_a_partir_de_meus_eventos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L574); [log L453](evidencias/functional.log#L453) (1 métodos) |
| [TC-S1-US31241-CA31240](../tests-specs/funcionais/sprint-1/feature-30581-exclusao-de-evento.md) / unica | Excluir evento a partir dos detalhes | Passou: asserções satisfeitas | [`test_excluir_a_partir_dos_detalhes`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L578); [log L455](evidencias/functional.log#L455) (1 métodos) |
| [TC-S1-US31241-bloqueio-inscritos](../tests-specs/funcionais/sprint-1/feature-30581-exclusao-de-evento.md) / unica | Bloquear exclusão de evento com inscrições | AssertionError: 500 != 409 | [`test_retornar_409_e_preservar_evento_com_inscritos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L582); [log L461](evidencias/functional.log#L461) (2 métodos) |
| [TC-S1-US31135-CA31204](../tests-specs/funcionais/sprint-1/feature-30582-alteracao-de-evento.md) / unica | Salvar alteração e sair para os detalhes | Passou: asserções satisfeitas | [`test_salvar_e_sair_para_detalhes`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L621); [log L407](evidencias/functional.log#L407) (1 métodos) |
| [TC-S1-US31135-CA31205](../tests-specs/funcionais/sprint-1/feature-30582-alteracao-de-evento.md) / unica | Salvar alteração e continuar editando | Passou: asserções satisfeitas | [`test_salvar_e_continuar_editando`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L625); [log L405](evidencias/functional.log#L405) (1 métodos) |
| [TC-S1-US31243-CA31244](../tests-specs/funcionais/sprint-1/feature-30582-alteracao-de-evento.md) / unica | Abrir alteração pela listagem da organização | Passou: asserções satisfeitas | [`test_abrir_formulario_por_meus_eventos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L629); [log L387](evidencias/functional.log#L387) (1 métodos) |
| [TC-S1-US31247-CA31245](../tests-specs/funcionais/sprint-1/feature-30582-alteracao-de-evento.md) / unica | Abrir alteração pelos detalhes do evento | Passou: asserções satisfeitas | [`test_abrir_formulario_pelos_detalhes`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L633); [log L385](evidencias/functional.log#L385) (1 métodos) |

#### Evidências das falhas

**TC-S1-US32113-CA32130** - 1 ocorrência(s). [`test_salvar_e_sair_para_meus_eventos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L850); [log L341](evidencias/functional.log#L341).

```text
apps.organization.tests.functional.test_eventos.CadastroEventoTests.test_salvar_e_sair_para_meus_eventos
TC-S1-US32113-CA32130 / unica
AssertionError: '/event/novo-mutirao/details/' != '/event/list/my'
```

**TC-S1-US31241-bloqueio-inscritos** - 1 ocorrência(s). [`test_retornar_409_e_preservar_evento_com_inscritos`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L582); [log L461](evidencias/functional.log#L461).

```text
apps.organization.tests.functional.test_eventos.ExclusaoEventoTests.test_retornar_409_e_preservar_evento_com_inscritos
TC-S1-US31241-bloqueio-inscritos / unica
AssertionError: 500 != 409
```

**TC-S1-US31125-CA31563** - 1 ocorrência(s). [`test_listar_somente_futuros_e_em_andamento`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L811); [log L485](evidencias/functional.log#L485).

```text
apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_listar_somente_futuros_e_em_andamento
TC-S1-US31125-CA31563 / unica
AssertionError: Element counts were not equal:
```

**TC-S1-US31125-CA31564** - 1 ocorrência(s). [`test_mostrar_nome_data_local_e_organizacao`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L815); [log L487](evidencias/functional.log#L487).

```text
apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_mostrar_nome_data_local_e_organizacao
TC-S1-US31125-CA31564 / unica
AssertionError: 'Casa Amiga' not found in '<article class="event-card grid min-w-0 gap-3 rounded-xl border border-slate-200 bg-white p-3 shadow-sm sm:px-4">\n            <div class="event-card-summary min-w-0">
```

**TC-S1-US31133-CA32217** - 1 ocorrência(s). [`test_mostrar_nome_data_local_e_organizacao`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/organization/tests/functional/test_eventos.py#L929); [log L545](evidencias/functional.log#L545).

```text
apps.organization.tests.functional.test_eventos.MeusEventosTests.test_mostrar_nome_data_local_e_organizacao
TC-S1-US31133-CA32217 / unica
AssertionError: 'Casa Amiga' not found in '<article class="event-card grid min-w-0 gap-3 rounded-xl border border-slate-200 bg-white p-3 shadow-sm sm:px-4">\n            <div class="event-card-summary min-w-0">
```


### volunteer

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S1-US31127-inscricao](../tests-specs/funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md) / unica | Inscrever voluntário em evento disponível | Passou: asserções satisfeitas | [`test_inscrever_voluntario_em_evento_com_vagas`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/volunteer/tests/functional/test_inscricoes.py#L212); [log L1003](evidencias/functional.log#L1003) (1 métodos) |
| [TC-S1-US31127-duplicidade](../tests-specs/funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md) / unica | Impedir inscrição duplicada | Passou: asserções satisfeitas | [`test_impedir_inscricao_duplicada`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/volunteer/tests/functional/test_inscricoes.py#L208); [log L1001](evidencias/functional.log#L1001) (1 métodos) |
| [SPEC-S1-US31127-evento-indisponivel](../tests-specs/funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md) / V01 | Evento encerrado → 409; sem inscrição | AssertionError: 302 != 409 | [`test_recusar_inscricao_em_evento_encerrado`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/volunteer/tests/functional/test_inscricoes.py#L200); [log L1007](evidencias/functional.log#L1007) (1 métodos) |
| [SPEC-S1-US31127-evento-indisponivel](../tests-specs/funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md) / V02 | Evento aberto, sem vagas → 302 com feedback de falta de vagas; sem inscrição | Passou: asserções satisfeitas | [`test_recusar_inscricao_em_evento_lotado`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/volunteer/tests/functional/test_inscricoes.py#L204); [log L1009](evidencias/functional.log#L1009) (1 métodos) |

#### Evidências das falhas

**SPEC-S1-US31127-evento-indisponivel** - 1 ocorrência(s). [`test_recusar_inscricao_em_evento_encerrado`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/volunteer/tests/functional/test_inscricoes.py#L200); [log L1007](evidencias/functional.log#L1007).

```text
apps.volunteer.tests.functional.test_inscricoes.InscricaoTests.test_recusar_inscricao_em_evento_encerrado
SPEC-S1-US31127-evento-indisponivel / V01
AssertionError: 302 != 409
```


### user

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S1-US31140-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / unica | Cadastrar voluntário pelo formulário | Passou: asserções satisfeitas | [`test_volunteer_signup`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L35); [log L937](evidencias/functional.log#L937) (1 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V01 | CPF = 11111111111 → Erro em cpf | Passou: asserções satisfeitas | [`test_volunteer_invalid_v01`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L921](evidencias/functional.log#L921) (2 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V02 | CPF = CPF de Clara → Erro em cpf | AssertionError: 302 != 200 | [`test_volunteer_invalid_v02`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L923](evidencias/functional.log#L923) (2 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V03 | E-mail = CLARA@EXAMPLE.COM → Erro em email | Passou: asserções satisfeitas | [`test_volunteer_invalid_v03`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L925](evidencias/functional.log#L925) (2 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V04 | username vazio → Erro em username | Passou: asserções satisfeitas | [`test_volunteer_invalid_v04`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L927](evidencias/functional.log#L927) (2 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V05 | Confirmação diferente da senha → Erro em password2 | Passou: asserções satisfeitas | [`test_volunteer_invalid_v05`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L929](evidencias/functional.log#L929) (2 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V06 | Senha e confirmação = 123 → Erro de senha | Passou: asserções satisfeitas | [`test_volunteer_invalid_v06`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L931](evidencias/functional.log#L931) (2 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V07 | Nome vazio → Erro em name | Passou: asserções satisfeitas | [`test_volunteer_invalid_v07`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L933](evidencias/functional.log#L933) (2 métodos) |
| [SPEC-S1-US31140-validacoes-cadastro](../tests-specs/funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md) / V08 | E-mail = sem-arroba → Erro em email | Passou: asserções satisfeitas | [`test_volunteer_invalid_v08`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L935](evidencias/functional.log#L935) (2 métodos) |
| [TC-S1-US31100-CA32188](../tests-specs/funcionais/sprint-1/feature-30420-alteracao-dos-dados-do-perfil.md) / unica | Confirmar alteração do perfil no admin | Passou: asserções satisfeitas | [`test_admin_change_name`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L101); [log L833](evidencias/functional.log#L833) (1 métodos) |
| [TC-S1-US31101-CA32192](../tests-specs/funcionais/sprint-1/feature-30421-exclusao-do-perfil.md) / unica | Desativar perfil sem exclusão física | Passou: asserções satisfeitas | [`test_admin_deactivation_soft`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L113); [log L841](evidencias/functional.log#L841) (1 métodos) |
| [TC-S1-US31101-CA32193](../tests-specs/funcionais/sprint-1/feature-30421-exclusao-do-perfil.md) / unica | Ocultar e impedir exclusão física pelo admin | Passou: asserções satisfeitas | [`test_admin_physical_delete_forbidden`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L124); [log L859](evidencias/functional.log#L859) (1 métodos) |
| [TC-S1-US31101-CA32194](../tests-specs/funcionais/sprint-1/feature-30421-exclusao-do-perfil.md) / unica | Solicitar confirmação da desativação | Passou: asserções satisfeitas | [`test_admin_deactivation_confirmation`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L137); [log L839](evidencias/functional.log#L839) (1 métodos) |
| [TC-S1-US31101-CA32195](../tests-specs/funcionais/sprint-1/feature-30421-exclusao-do-perfil.md) / unica | Impedir acesso de usuário desativado | Passou: asserções satisfeitas | [`test_inactive_login_and_existing_session`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L151); [log L881](evidencias/functional.log#L881) (1 métodos) |
| [TC-S1-US31101-CA32196](../tests-specs/funcionais/sprint-1/feature-30421-exclusao-do-perfil.md) / unica | Reativar perfil desativado | Passou: asserções satisfeitas | [`test_reactivate_restores_login`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L164); [log L919](evidencias/functional.log#L919) (1 métodos) |
| [TC-S1-US31137-login](../tests-specs/funcionais/sprint-1/feature-30665-acesso-ao-sistema-com-dados-pessoas-basicos.md) / unica | Autenticar com e-mail e senha | Passou: asserções satisfeitas | [`test_login`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L75); [log L887](evidencias/functional.log#L887) (1 métodos) |
| [SPEC-S1-US31137-credenciais-invalidas](../tests-specs/funcionais/sprint-1/feature-30665-acesso-ao-sistema-com-dados-pessoas-basicos.md) / V01 | E-mail de Clara; senha incorreta → Mensagem de erro; sem autenticação | Passou: asserções satisfeitas | [`test_invalid_credentials_v01`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L313); [log L883](evidencias/functional.log#L883) (1 métodos) |
| [SPEC-S1-US31137-credenciais-invalidas](../tests-specs/funcionais/sprint-1/feature-30665-acesso-ao-sistema-com-dados-pessoas-basicos.md) / V02 | E-mail inexistente; senha qualquer → Mensagem de erro; sem autenticação | Passou: asserções satisfeitas | [`test_invalid_credentials_v02`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L313); [log L885](evidencias/functional.log#L885) (1 métodos) |
| [TC-S1-US31136-CA32111](../tests-specs/funcionais/sprint-1/feature-30902-encerramento-de-sessao.md) / unica | Encerrar sessão autenticada | Passou: asserções satisfeitas | [`test_logout`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L85); [log L889](evidencias/functional.log#L889) (1 métodos) |
| [TC-S1-US31136-CA32112](../tests-specs/funcionais/sprint-1/feature-30902-encerramento-de-sessao.md) / unica | Impedir acesso restrito após logout | Passou: asserções satisfeitas | [`test_logout_private_access`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L94); [log L891](evidencias/functional.log#L891) (1 métodos) |
| [TC-S1-US31092-CA32179](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / unica | Consultar usuário no admin | Passou: asserções satisfeitas | [`test_admin_consult_user`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L177); [log L837](evidencias/functional.log#L837) (1 métodos) |
| [TC-S1-US31092-CA32180](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / unica | Exibir colunas da listagem administrativa | Passou: asserções satisfeitas | [`test_admin_columns`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L187); [log L835](evidencias/functional.log#L835) (1 métodos) |
| [SPEC-S1-US31092-CA32181](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V01 | Tipo = voluntário → Clara | Passou: asserções satisfeitas | [`test_admin_filter_v01`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L329); [log L843](evidencias/functional.log#L843) (1 métodos) |
| [SPEC-S1-US31092-CA32181](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V02 | Tipo = organização → Casa Amiga | Passou: asserções satisfeitas | [`test_admin_filter_v02`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L329); [log L845](evidencias/functional.log#L845) (1 métodos) |
| [SPEC-S1-US31092-CA32181](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V03 | Situação = ativo → Administradora e Clara | Passou: asserções satisfeitas | [`test_admin_filter_v03`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L329); [log L847](evidencias/functional.log#L847) (1 métodos) |
| [SPEC-S1-US31092-CA32181](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V04 | Situação = inativo → Casa Amiga | Passou: asserções satisfeitas | [`test_admin_filter_v04`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L329); [log L849](evidencias/functional.log#L849) (1 métodos) |
| [SPEC-S1-US31092-CA32181](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V05 | Busca = Clara → Clara | Passou: asserções satisfeitas | [`test_admin_filter_v05`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L329); [log L851](evidencias/functional.log#L851) (1 métodos) |
| [SPEC-S1-US31092-CA32181](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V06 | Busca = clara@example.com → Clara | Passou: asserções satisfeitas | [`test_admin_filter_v06`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L329); [log L853](evidencias/functional.log#L853) (1 métodos) |
| [SPEC-S1-US31092-CA32181](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V07 | Tipo = organização; situação = inativo → Casa Amiga | Passou: asserções satisfeitas | [`test_admin_filter_v07`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L329); [log L855](evidencias/functional.log#L855) (1 métodos) |
| [TC-S1-US31092-CA32182](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / unica | Preservar sigilo da senha na consulta | Passou: asserções satisfeitas | [`test_admin_password_not_visible`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L202); [log L857](evidencias/functional.log#L857) (1 métodos) |
| [TC-S1-US31093-perfil-proprio](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / unica | Consultar a própria conta com campos mínimos | Passou: asserções satisfeitas | [`test_own_profile`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L210); [log L911](evidencias/functional.log#L911) (1 métodos) |
| [SPEC-S1-US31093-acesso](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V01 | Anônimo; alvo ativo → 302 para login | Passou: asserções satisfeitas | [`test_profile_access_v01`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L356); [log L913](evidencias/functional.log#L913) (1 métodos) |
| [SPEC-S1-US31093-acesso](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V02 | Autenticado; alvo inexistente → 404 | Passou: asserções satisfeitas | [`test_profile_access_v02`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L356); [log L915](evidencias/functional.log#L915) (1 métodos) |
| [SPEC-S1-US31093-acesso](../tests-specs/funcionais/sprint-1/feature-30909-consulta-de-perfil-de-usuario.md) / V03 | Autenticado; alvo inativo → 404 | Passou: asserções satisfeitas | [`test_profile_access_v03`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L356); [log L917](evidencias/functional.log#L917) (1 métodos) |

#### Evidências das falhas

**SPEC-S1-US31140-validacoes-cadastro** - 2 ocorrência(s). [`test_volunteer_invalid_v02`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/user/tests/functional/test_contas.py#L299); [log L923](evidencias/functional.log#L923).

```text
apps.user.tests.functional.test_contas.AccountsHTTPTests.test_volunteer_invalid_v02
SPEC-S1-US31140-validacoes-cadastro / V02
AssertionError: 302 != 200
```


### social

| Caso / variação | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- |
| [TC-S1-US31102-CA32123](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / unica | Cadastrar post pela interface do feed | Passou: asserções satisfeitas | [`test_create_post`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L48); [log L677](evidencias/functional.log#L677) (1 métodos) |
| [TC-S1-US31102-CA32124](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / unica | Vincular o post ao autor autenticado | Passou: asserções satisfeitas | [`test_author_from_session`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L56); [log L611](evidencias/functional.log#L611) (1 métodos) |
| [SPEC-S1-US31102-CA32125](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / V01 | Conteúdo = vazio → Publicação rejeitada | Passou: asserções satisfeitas | [`test_create_empty_V01`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L264); [log L665](evidencias/functional.log#L665) (1 métodos) |
| [SPEC-S1-US31102-CA32125](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / V02 | Conteúdo = três espaços → Publicação rejeitada | Passou: asserções satisfeitas | [`test_create_empty_V02`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L264); [log L667](evidencias/functional.log#L667) (1 métodos) |
| [TC-S1-US31102-CA32126](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / unica | Registrar automaticamente a data do post | Passou: asserções satisfeitas | [`test_data_automatica_post`](../apps/social/tests/unit/test_models.py#L27); [log L583](evidencias/functional.log#L583) (2 métodos) |
| [SPEC-S1-US31102-limites-post](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / V01 | Título com 150 caracteres; conteúdo com 1000 → Aceitar; criar exatamente um post | Passou: asserções satisfeitas | [`test_create_limits_V01`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L264); [log L669](evidencias/functional.log#L669) (1 métodos) |
| [SPEC-S1-US31102-limites-post](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / V02 | Título com 151 caracteres; conteúdo válido → Rejeitar em title; nenhum post | Passou: asserções satisfeitas | [`test_create_limits_V02`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L264); [log L671](evidencias/functional.log#L671) (1 métodos) |
| [SPEC-S1-US31102-limites-post](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / V03 | Título válido; conteúdo com 1001 caracteres → Rejeitar em content; nenhum post | Passou: asserções satisfeitas | [`test_create_limits_V03`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L264); [log L673](evidencias/functional.log#L673) (1 métodos) |
| [SPEC-S1-US31102-limites-post](../tests-specs/funcionais/sprint-1/feature-30951-cadastro-de-post.md) / V04 | Título somente espaços; conteúdo válido → Rejeitar em title; nenhum post | Passou: asserções satisfeitas | [`test_create_limits_V04`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L264); [log L675](evidencias/functional.log#L675) (1 métodos) |
| [SPEC-S1-US31108-CA32402](../tests-specs/funcionais/sprint-1/feature-30963-exclusao-de-post.md) / V01 | GET → Rejeitar método; manter post | Passou: asserções satisfeitas | [`test_delete_get`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L284); [log L695](evidencias/functional.log#L695) (1 métodos) |
| [SPEC-S1-US31108-CA32402](../tests-specs/funcionais/sprint-1/feature-30963-exclusao-de-post.md) / V02 | POST confirmado → Aceitar exclusão; remover post | Passou: asserções satisfeitas | [`test_delete_post`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L284); [log L701](evidencias/functional.log#L701) (1 métodos) |
| [TC-S1-US31108-CA32404](../tests-specs/funcionais/sprint-1/feature-30963-exclusao-de-post.md) / unica | Impedir exclusão do post de outro autor | Passou: asserções satisfeitas | [`test_delete_other_post`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L91); [log L697](evidencias/functional.log#L697) (1 métodos) |
| [TC-S1-US31108-exclusao-propria](../tests-specs/funcionais/sprint-1/feature-30963-exclusao-de-post.md) / unica | Excluir post próprio e retornar ao feed | Passou: asserções satisfeitas | [`test_delete_own_permanently`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L101); [log L699](evidencias/functional.log#L699) (1 métodos) |
| [TC-S1-US31103-CA32131](../tests-specs/funcionais/sprint-1/feature-30970-consulta-de-post-no-feed.md) / unica | Apresentar dados dos posts no feed | Passou: asserções satisfeitas | [`test_feed_attributes`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L67); [log L745](evidencias/functional.log#L745) (1 métodos) |
| [TC-S1-US31103-CA32132](../tests-specs/funcionais/sprint-1/feature-30970-consulta-de-post-no-feed.md) / unica | Ordenar o feed do mais recente ao mais antigo | Passou: asserções satisfeitas | [`test_feed_chronological_order`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L79); [log L747](evidencias/functional.log#L747) (1 métodos) |
| [TC-S1-US31103-CA32133](../tests-specs/funcionais/sprint-1/feature-30970-consulta-de-post-no-feed.md) / unica | Informar feed vazio | Passou: asserções satisfeitas | [`test_feed_empty`](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/social/tests/functional/test_posts.py#L87); [log L749](evidencias/functional.log#L749) (1 métodos) |
## Inscrição em evento: evidência atual

A classe `InscricaoTests`, no app `volunteer`, contém nove cenários. Sucesso cria exatamente uma inscrição do usuário da sessão e retorna aos detalhes; duplicidade mantém um vínculo; lotação preserva o banco; método GET e ausência de CSRF são recusados; payload com outro voluntário é ignorado. O cenário de evento encerrado falha porque a aplicação aceita a inscrição.

Trecho da execução atual:

```text
test_anonimo_nao_consegue_inscrever ... Passou
test_evento_inexistente_retorna_404_sem_criar_inscricao ... Passou
test_exigir_post_e_csrf_com_controle_positivo ... Passou
test_impedir_inscricao_duplicada ... Passou
test_inscrever_voluntario_em_evento_com_vagas ... Passou
test_organizacao_nao_consegue_inscrever ... Passou
test_payload_nao_pode_escolher_outro_voluntario ... Passou
test_recusar_inscricao_em_evento_encerrado ... Falhou
test_recusar_inscricao_em_evento_lotado ... Passou
```

[Abrir o teste de inscrição](https://github.com/domuss/voluntree/blob/efe9a173269aa969406cba7eb3eade1747e637a2/apps/volunteer/tests/functional/test_inscricoes.py) e [log completo](evidencias/functional.log).

## Evidências visuais anteriores preservadas

As capturas abaixo são da execução visual anterior, no mesmo commit da aplicação. Não foram refeitas nesta reorganização e não contam como execução dos testes funcionais atuais. Elas documentam a página de confirmação separada e a ausência de acesso ao perfil próprio no menu.

![Página de exclusão separada; a spec exige modal](evidencias/confirmacao-evento-ausente.png)

![Menu sem link para a página do próprio perfil](evidencias/perfil-menu-ausente.png)

## Limites da execução atual

Confirmações visuais, cancelamento de diálogos, JavaScript dos contadores, seletor nativo de data, carregamento de CSS, responsividade, câmera e leitura visual de QRCode não são executados pelo Client. Esses requisitos ficam sem nova validação visual; não são convertidos em Passou por inspeção de HTML.

Os casos exclusivamente visuais/jornadas abaixo não foram executados na suíte atual. Não representam bloqueio do ambiente: a automação de navegador foi retirada do escopo solicitado. As verificações HTTP complementares permanecem na tabela anterior.

| Caso | Variações sem execução atual |
| --- | --- |
| TC-S1-US32113-CA32128 | unica |
| TC-S1-US32113-CA32138 | unica |
| TC-S1-US32113-CA32139 | unica |
| TC-S1-US31135-CA31201 | unica |
| TC-S1-US31135-CA31208 | unica |
| TC-S1-US31135-CA31210 | unica |
| TC-S1-US31108-CA32401 | unica |

## Reprodução e evidência bruta

```bash
.venv/bin/python manage.py test apps --tag=functional --verbosity 2
```

[Log funcional completo](evidencias/functional.log), [execução conjunta](evidencias/todos.log) e [comandos por app](../apps/core/tests/README.md). Os códigos de saída indicam falha enquanto os desvios da aplicação persistirem. Nenhum ticket foi criado no OpenProject.
