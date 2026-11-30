# Especificações de testes unitários

[Índice geral](../README.md) · [Testes existentes](existentes.md) · [Dados e contratos funcionais](../funcionais/README.md) · [Unitários da Sprint 3](sprint-3.md)

A especificação das Sprints 1 e 2 prevê **34 itens de unidade/componente** e **4 de infraestrutura**, vinculados a 18 casos. Quatorze casos também possuem cenários funcionais: aqui se verifica a regra focal, sem executar os passos de interface. Os quatro casos exclusivos de infraestrutura estão abaixo. Os quatro casos de componente da Sprint 3 e os nove métodos correspondentes estão no [plano unitário da entrega de Davi](sprint-3.md).

Usar unittest/SimpleTestCase quando não houver banco e TestCase quando o componente exigir persistência. Não usar Client nem navegador como prova de uma unidade isolada. Preparar somente os dados necessários e restaurar o estado antes de cada variação. Para violations de constraints, usar transaction.atomic() interno e conferir o banco após rollback do savepoint.

O [inventário existente](existentes.md) preserva a classificação histórica “unitários” de 79 métodos; vários usam Client e banco e têm responsabilidade de integração HTTP. Reaproveitar um método somente quando suas asserções comprovarem integralmente o item especificado. Não atribuir cobertura de JavaScript a verificações de HTML.

## Unidade: SPEC-S1-US31124-CA31606 — Apresentar disponibilidade de inscrição

**Sprint:** Sprint 1. **Feature:** #30540. **US:** #31124. **CAs:** 31606.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Apresentar disponibilidade de inscrição](../funcionais/sprint-1/feature-30540-consulta-dos-dados-de-um-evento-especifico.md).

**Dados:** Usuário autenticado; preparar separadamente cada estado da tabela. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Evento futuro; 10 vagas; 2 inscritos | apps.organization.models.Event.remaining_spots | Criar o evento e inscrições da variação e ler remaining_spots | remaining_spots = spots menos quantidade de inscrições; 8 na V01 e 0 na V02; estado temporal é coberto no HTTP |
| V02 | Evento futuro; 2 vagas; 2 inscritos | apps.organization.models.Event.remaining_spots | Criar o evento e inscrições da variação e ler remaining_spots | remaining_spots = spots menos quantidade de inscrições; 8 na V01 e 0 na V02; estado temporal é coberto no HTTP |

**Arquivo sugerido:** `tests/unit/test_eventos_detalhes.py`. **Métodos:** `test_spec_s1_us31124_ca31606_v01`, `test_spec_s1_us31124_ca31606_v02`.

## Unidade: TC-S1-US31127-duplicidade — Impedir inscrição duplicada

**Sprint:** Sprint 1. **Feature:** #30541. **US:** #31127. **CAs:** Sem CA formal.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Impedir inscrição duplicada](../funcionais/sprint-1/feature-30541-inscricao-em-um-evento.md).

**Dados:** Clara autenticada e já inscrita em Mutirão. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.volunteer.models.Subscription | Criar mesma combinação volunteer/event duas vezes dentro de atomic controlado | Restrição de unicidade impede o segundo registro; exatamente uma inscrição |

**Arquivo sugerido:** `tests/unit/test_inscricoes.py`. **Métodos:** `test_tc_s1_us31127_duplicidade`.

## Unidade: TC-S1-US32113-data-passada — Rejeitar evento com data passada

**Sprint:** Sprint 1. **Feature:** #30577. **US:** #32113. **CAs:** Sem CA formal.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Rejeitar evento com data passada](../funcionais/sprint-1/feature-30577-cadastro-de-evento.md).

**Dados:** ONG autenticada; demais dados do evento válidos. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.organization.forms.EventForm | Validar form completo com event_date no passado | Form inválido; erro event_date; nenhum evento salvo |

**Arquivo sugerido:** `tests/unit/test_eventos_gestao.py`. **Métodos:** `test_tc_s1_us32113_data_passada`.

## Unidade: SPEC-S1-US31102-CA32125 — Rejeitar post sem conteúdo

**Sprint:** Sprint 1. **Feature:** #30951. **US:** #31102. **CAs:** 32125.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Rejeitar post sem conteúdo](../funcionais/sprint-1/feature-30951-cadastro-de-post.md).

**Dados:** Clara autenticada; título preenchido com Ação solidária. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Conteúdo = vazio | apps.social.forms.PostForm | Instanciar PostForm com os dados da variação e chamar is_valid | Validade e campo de erro correspondem à variação; nenhum post é salvo pelo form inválido |
| V02 | Conteúdo = três espaços | apps.social.forms.PostForm | Instanciar PostForm com os dados da variação e chamar is_valid | Validade e campo de erro correspondem à variação; nenhum post é salvo pelo form inválido |

**Arquivo sugerido:** `tests/unit/test_posts.py`. **Métodos:** `test_spec_s1_us31102_ca32125_v01`, `test_spec_s1_us31102_ca32125_v02`.

## Unidade: TC-S1-US31102-CA32126 — Registrar automaticamente a data do post

**Sprint:** Sprint 1. **Feature:** #30951. **US:** #31102. **CAs:** 32126.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Registrar automaticamente a data do post](../funcionais/sprint-1/feature-30951-cadastro-de-post.md).

**Dados:** Clara autenticada; relógio do ambiente conhecido. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.social.models.Post | Criar Post com autor conhecido e relógio controlado | created_at é preenchido automaticamente no intervalo controlado |

**Arquivo sugerido:** `tests/unit/test_posts.py`. **Métodos:** `test_tc_s1_us31102_ca32126`.

## Unidade: SPEC-S2-US32622-CA32620 — Cadastrar evento com credenciamento opcional

**Sprint:** Sprint 2. **Feature:** #32616. **US:** #32622. **CAs:** 32620.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Cadastrar evento com credenciamento opcional](../funcionais/sprint-2/feature-32616-credenciamento-do-evento.md).

**Dados:** ONG autenticada; dados válidos de eventos com títulos distintos. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Credenciamento ativado | apps.organization.forms.EventForm | Validar e salvar EventForm com a flag da variação | Form válido; check_in_activated preserva True ou False conforme a entrada |
| V02 | Credenciamento desativado | apps.organization.forms.EventForm | Validar e salvar EventForm com a flag da variação | Form válido; check_in_activated preserva True ou False conforme a entrada |

**Arquivo sugerido:** `tests/unit/test_credenciamento.py`. **Métodos:** `test_spec_s2_us32622_ca32620_v01`, `test_spec_s2_us32622_ca32620_v02`.

## Unidade: TC-S2-US32680-CA32621 — Mostrar confirmação de presença na inscrição

**Sprint:** Sprint 2. **Feature:** #32616. **US:** #32680. **CAs:** 32621.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Mostrar confirmação de presença na inscrição](../funcionais/sprint-2/feature-32616-credenciamento-do-evento.md).

**Dados:** ONG organizadora autenticada; Clara inscrita em evento com credenciamento ativo, inicialmente sem presença. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.volunteer.models.Subscription.showed_up | Observar a propriedade com showed_up_at nulo e preenchido | False sem horário e True com horário; não exige outro booleano persistido |

**Arquivo sugerido:** `tests/unit/test_credenciamento.py`. **Métodos:** `test_tc_s2_us32680_ca32621`.

## Unidade: TC-S1-US31241-bloqueio-inscritos — Bloquear exclusão de evento com inscrições

**Sprint:** Sprint 1. **Feature:** #30581. **US:** #31241. **CAs:** Sem CA formal.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Bloquear exclusão de evento com inscrições](../funcionais/sprint-1/feature-30581-exclusao-de-evento.md).

**Dados:** Casa Amiga autenticada; Mutirão possui inscrição de Clara. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.organization.models.Event / Subscription.event | Tentar Event.delete com inscrição existente | Proteção do relacionamento impede remoção; evento e inscrição preservados; resposta HTTP 409 é responsabilidade do teste HTTP |

**Arquivo sugerido:** `tests/unit/test_eventos_exclusao.py`. **Métodos:** `test_tc_s1_us31241_bloqueio_inscritos`.

## Unidade: SPEC-S1-US31140-validacoes-cadastro — Rejeitar cadastro inválido de voluntário

**Sprint:** Sprint 1. **Feature:** #30408. **US:** #31140. **CAs:** Sem CA formal.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Rejeitar cadastro inválido de voluntário](../funcionais/sprint-1/feature-30408-cadastro-basico-de-voluntario.md).

**Dados:** Clara já cadastrada; formulário NOVO válido, alterando somente o campo indicado; guardar contagens de User e Volunteer. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | CPF = 11111111111 | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em cpf; is_valid=False; sem User/perfil parcial |
| V02 | CPF = CPF de Clara | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em cpf; is_valid=False; sem User/perfil parcial |
| V03 | E-mail = CLARA@EXAMPLE.COM | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em email; is_valid=False; sem User/perfil parcial |
| V04 | username vazio | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em username; is_valid=False; sem User/perfil parcial |
| V05 | Confirmação diferente da senha | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em password2; is_valid=False; sem User/perfil parcial |
| V06 | Senha e confirmação = 123 | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro de senha; is_valid=False; sem User/perfil parcial |
| V07 | Nome vazio | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em name; is_valid=False; sem User/perfil parcial |
| V08 | E-mail = sem-arroba | apps.user.forms.VolunteerSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em email; is_valid=False; sem User/perfil parcial |

**Arquivo sugerido:** `tests/unit/test_cadastros.py`. **Métodos:** `test_spec_s1_us31140_validacoes_cadastro_v01`, `test_spec_s1_us31140_validacoes_cadastro_v02`, `test_spec_s1_us31140_validacoes_cadastro_v03`, `test_spec_s1_us31140_validacoes_cadastro_v04`, `test_spec_s1_us31140_validacoes_cadastro_v05`, `test_spec_s1_us31140_validacoes_cadastro_v06`, `test_spec_s1_us31140_validacoes_cadastro_v07`, `test_spec_s1_us31140_validacoes_cadastro_v08`.

## Unidade: SPEC-S2-US31141-validacoes-cadastro — Rejeitar cadastro inválido de organização

**Sprint:** Sprint 2. **Feature:** #30410. **US:** #31141. **CAs:** Sem CA formal.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Rejeitar cadastro inválido de organização](../funcionais/sprint-2/feature-30410-cadastro-basico-de-organizacao.md).

**Dados:** Casa Amiga existente; formulário NOVO válido; mudar somente a entrada da variação; guardar contagens de User e Organization. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | CNPJ = 11111111111111 | apps.user.forms.OrganizationSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em cnpj; is_valid=False; sem User/perfil parcial |
| V02 | CNPJ = CNPJ de Casa Amiga | apps.user.forms.OrganizationSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em cnpj; is_valid=False; sem User/perfil parcial |
| V03 | E-mail = ONG@EXAMPLE.COM | apps.user.forms.OrganizationSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em email; is_valid=False; sem User/perfil parcial |
| V04 | Confirmação diferente da senha | apps.user.forms.OrganizationSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em password2; is_valid=False; sem User/perfil parcial |
| V05 | username vazio | apps.user.forms.OrganizationSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro em username; is_valid=False; sem User/perfil parcial |
| V06 | Senha e confirmação = 123 | apps.user.forms.OrganizationSignUpForm | Validar o form NOVO, alterando somente o campo da variação | Erro de senha; is_valid=False; sem User/perfil parcial |
| V07 | CASA armazenada sem máscara (11222333000181); enviar 11.222.333/0001-81 | apps.user.forms.OrganizationSignUpForm | Recriar CASA com CNPJ no formato armazenado da variação; validar formulário NOVO com entrada no formato oposto; conferir erro no campo e ausência de gravação parcial | Erro em cnpj para documento existente com formato oposto; contagens de User/Organization inalteradas; demais campos válidos |
| V08 | CASA armazenada com máscara (11.222.333/0001-81); enviar 11222333000181 | apps.user.forms.OrganizationSignUpForm | Recriar CASA com CNPJ no formato armazenado da variação; validar formulário NOVO com entrada no formato oposto; conferir erro no campo e ausência de gravação parcial | Erro em cnpj para documento existente com formato oposto; contagens de User/Organization inalteradas; demais campos válidos |

**Arquivo sugerido:** `tests/unit/test_cadastros.py`. **Métodos:** `test_spec_s2_us31141_validacoes_cadastro_v01`, `test_spec_s2_us31141_validacoes_cadastro_v02`, `test_spec_s2_us31141_validacoes_cadastro_v03`, `test_spec_s2_us31141_validacoes_cadastro_v04`, `test_spec_s2_us31141_validacoes_cadastro_v05`, `test_spec_s2_us31141_validacoes_cadastro_v06`, `test_spec_s2_us31141_validacoes_cadastro_v07`, `test_spec_s2_us31141_validacoes_cadastro_v08`.

## Unidade: SPEC-S1-US31102-limites-post — Validar limites de título e conteúdo do post

**Sprint:** Sprint 1. **Feature:** #30951. **US:** #31102. **CAs:** Sem CA formal.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Validar limites de título e conteúdo do post](../funcionais/sprint-1/feature-30951-cadastro-de-post.md).

**Dados:** Clara autenticada; formulário de post; repetir caracteres ASCII para tornar os limites inequívocos. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| V01 | Título com 150 caracteres; conteúdo com 1000 | apps.social.forms.PostForm | Instanciar PostForm com os dados da variação e chamar is_valid | Validade e campo de erro correspondem à variação; nenhum post é salvo pelo form inválido |
| V02 | Título com 151 caracteres; conteúdo válido | apps.social.forms.PostForm | Instanciar PostForm com os dados da variação e chamar is_valid | Validade e campo de erro correspondem à variação; nenhum post é salvo pelo form inválido |
| V03 | Título válido; conteúdo com 1001 caracteres | apps.social.forms.PostForm | Instanciar PostForm com os dados da variação e chamar is_valid | Validade e campo de erro correspondem à variação; nenhum post é salvo pelo form inválido |
| V04 | Título somente espaços; conteúdo válido | apps.social.forms.PostForm | Instanciar PostForm com os dados da variação e chamar is_valid | Validade e campo de erro correspondem à variação; nenhum post é salvo pelo form inválido |

**Arquivo sugerido:** `tests/unit/test_posts.py`. **Métodos:** `test_spec_s1_us31102_limites_post_v01`, `test_spec_s1_us31102_limites_post_v02`, `test_spec_s1_us31102_limites_post_v03`, `test_spec_s1_us31102_limites_post_v04`.

## Unidade: TC-S2-US31116-CA32612 — Impedir seguir a própria conta

**Sprint:** Sprint 2. **Feature:** #30982. **US:** #31116. **CAs:** 32612.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Impedir seguir a própria conta](../funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md).

**Dados:** Clara autenticada sem relação consigo mesma. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.user.models.Follow; prevent_self_follow | Tentar criar Follow(follower=Clara, followed=Clara) em atomic isolado; conferir IntegrityError e nenhum vínculo | Constraint real rejeita a violação; conferir estado após rollback do savepoint, sem HTTP nem navegador |

**Arquivo sugerido:** `tests/unit/test_seguir.py`. **Métodos:** `test_tc_s2_us31116_ca32612`.

## Unidade: TC-S2-US31116-CA32613 — Impedir seguimento duplicado

**Sprint:** Sprint 2. **Feature:** #30982. **US:** #31116. **CAs:** 32613.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Impedir seguimento duplicado](../funcionais/sprint-2/feature-30982-inclusao-de-conta-seguida.md).

**Dados:** Clara autenticada e já seguindo Casa Amiga. No navegador, abrir user:profile com o PK de User do alvo, diretamente ou pelo link de autoria do feed; o botão Seguir pertence à página da conta. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.user.models.Follow; unique_account_follow | Criar um Follow e tentar repetir o mesmo par em atomic isolado; conferir IntegrityError e exatamente um vínculo | Constraint real rejeita a violação; conferir estado após rollback do savepoint, sem HTTP nem navegador |

**Arquivo sugerido:** `tests/unit/test_seguir.py`. **Métodos:** `test_tc_s2_us31116_ca32613`.

## Unidade: TC-S2-US32634-CA32645 — Manter no máximo uma curtida por usuário e post

**Sprint:** Sprint 2. **Feature:** #32630. **US:** #32634. **CAs:** 32645.

**Objetivo:** verificar o componente abaixo; o cenário funcional relacionado está em [Manter no máximo uma curtida por usuário e post](../funcionais/sprint-2/feature-32630-curtida-em-post.md).

**Dados:** Clara autenticada; post ativo de CASA, inicialmente sem curtida de Clara. Consultar [dados comuns](../funcionais/README.md#dados-de-teste), sem criar sessão HTTP para validar formulário/modelo.

| Variação | Entrada | Componente real | Ação | Resultado esperado |
| --- | --- | --- | --- | --- |
| Caso único | Estado descrito nas pré-condições | apps.social.models.PostLike; unique_post_like | Criar um PostLike e tentar repetir o mesmo par em atomic isolado; conferir IntegrityError e exatamente um vínculo | Constraint real rejeita a violação; conferir estado após rollback do savepoint, sem HTTP nem navegador |

**Arquivo sugerido:** `tests/unit/test_curtidas.py`. **Métodos:** `test_tc_s2_us32634_ca32645`.

## Infraestrutura

Estes quatro casos verificam arquivos/configuração/repositório local, sem rede nem escrita no GitHub. Usar SimpleTestCase/unittest; a preparação do ambiente não conta como aprovação do produto.

### Sprint 1 — Feature #31145: Criação de repositório no Github

[Convenções e dados](../README.md)

**Classificação:** teste unitário de infraestrutura.

## US #31147 — Criação de repositório no Github

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** não preenchida no export.

**Tarefas:** nenhuma tarefa filha no export.

**Critérios de aceitação:** não encontrados para esta US nas fontes. Cenários derivados de US/tarefas abaixo não constituem novos CAs.
## Complementos da revisão de 21/10/2026

### TC-S1-US31147-repositorio — Verificar o repositório Git do projeto

**Objetivo:** Verificar o repositório Git do projeto.

**Origem:** Decisão/US/tarefa #31147. **Classificação:** teste unitário de infraestrutura.

**Pré-condições e dados:** Checkout local da baseline disponível; remote esperado https://github.com/domuss/voluntree. Usar as [fixtures e o relógio controlado](../funcionais/README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Executar git rev-parse --is-inside-work-tree e git remote get-url origin. | Checkout é um repositório Git e origin aponta para https://github.com/domuss/voluntree (aceitar URL SSH equivalente). |
| 2 | Consultar o commit da baseline. | Há um commit identificável; nenhum teste depende de escrever no GitHub ou de acesso de rede. |

**Regra/limite:** Cenário de infraestrutura derivado da US, não um CA novo. Não testar provisionamento remoto nem autorização do GitHub.

**Automação:** Unitário/infraestrutura. **Prontidão:** Pronto para implementação. Sem dependência de rede ou serviços externos.

### Sprint 1 — Feature #32144: Configuração do uv

[Convenções e dados](../README.md)

**Classificação:** teste unitário de infraestrutura.

## US #32151 — Configuração do uv

**Fonte:** Version `Sprint 1`; status `Closed`.

**Descrição da US:** não preenchida no export.

| Tarefa | Descrição | Sprint na fonte |
| --- | --- | --- |
| #32152 | Gerar pyproject.toml com uv | Sprint 1 |
| #32153 | Gerar .python-version com uv | Sprint 1 |
| #32154 | Gerar uv.lock com uv | Sprint 1 |

| Critério de aceitação original | Regra/descrição complementar | Sprint da fonte | Tratamento |
| --- | --- | --- | --- |
| #32146 — CA01 - O projeto deve ter pyproject.toml | — | Sprint 1 | Especificado abaixo |
| #32149 — CA02 - O projeto deve ter .python-version | — | Sprint 1 | Especificado abaixo |
| #32150 — CA03 - O projeto deve ter uv.lock | — | Sprint 1 | Especificado abaixo |


### TC-S1-US32151-CA32146 — Verificar arquivo pyproject.toml

**Objetivo:** Verificar arquivo pyproject.toml.

**Origem:** CA #32146. **Classificação:** teste unitário de infraestrutura.

**Pré-condições e dados:** Checkout da baseline disponível na raiz do projeto. Usar as [fixtures e o relógio controlado](../funcionais/README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar a raiz do repositório e localizar pyproject.toml. | O arquivo existe na baseline. |
| 2 | Abrir o arquivo para leitura. | O arquivo pode ser lido e está versionado no projeto. |

**Automação:** Unitário/infraestrutura. **Prontidão:** Pronto para implementação. Sem dependência de rede ou serviços externos.

### TC-S1-US32151-CA32149 — Verificar arquivo .python-version

**Objetivo:** Verificar arquivo .python-version.

**Origem:** CA #32149. **Classificação:** teste unitário de infraestrutura.

**Pré-condições e dados:** Checkout da baseline disponível na raiz do projeto. Usar as [fixtures e o relógio controlado](../funcionais/README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar a raiz do repositório e localizar .python-version. | O arquivo existe na baseline. |
| 2 | Abrir o arquivo para leitura. | O arquivo pode ser lido e está versionado no projeto. |

**Automação:** Unitário/infraestrutura. **Prontidão:** Pronto para implementação. Sem dependência de rede ou serviços externos.

### TC-S1-US32151-CA32150 — Verificar arquivo uv.lock

**Objetivo:** Verificar arquivo uv.lock.

**Origem:** CA #32150. **Classificação:** teste unitário de infraestrutura.

**Pré-condições e dados:** Checkout da baseline disponível na raiz do projeto. Usar as [fixtures e o relógio controlado](../funcionais/README.md#dados-de-teste); D é o dia de referência T0 no fuso America/Fortaleza.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Inspecionar a raiz do repositório e localizar uv.lock. | O arquivo existe na baseline. |
| 2 | Abrir o arquivo para leitura. | O arquivo pode ser lido e está versionado no projeto. |

**Automação:** Unitário/infraestrutura. **Prontidão:** Pronto para implementação. Sem dependência de rede ou serviços externos.
