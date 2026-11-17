# Bugs observados e possibilidades de melhoria

**Verificação:** 22/10/2026, America/Fortaleza. **Baseline:** `efe9a173269aa969406cba7eb3eade1747e637a2`.

Esta análise usa uma nova execução dos testes atuais, comparação dos resultados com as specs e inspeção do código relacionado. Não altera a aplicação, os testes ou os relatórios anteriores; não publica tickets no OpenProject.

## Como interpretar os achados

As falhas foram agrupadas por comportamento: vários métodos, rotas, verbos ou CAs podem apontar para o mesmo problema. A lista abaixo contém 19 grupos que explicam os 57 métodos com falha; não equivale a 57 bugs independentes nem prova que cada grupo tem causa técnica independente. As prioridades são sugestões para triagem.

Não houve falha de importação, preparação ou skip nesta rodada. Parte das falhas ocorre antes de avaliar todo o comportamento esperado, como a geração de QRCode sem rota. Esses passos posteriores continuam sem validação. O redirecionamento do admin é tratado como divergência de contrato a revisar, sem alegar quebra de autorização.

Os funcionais atuais fazem HTTP e persistência com o Client do Django. Eles não executam navegador, JavaScript, CSS, câmera ou as quatro jornadas completas. Presença de HTML ou um ID de spec na descrição não comprova todos os critérios da feature.

## Resultados inesperados por comportamento

### A01 — CPF duplicado aceito quando muda o formato

**Prioridade sugerida:** Alta. **Feature:** #30408 — Cadastro de voluntário. **Métodos com falha relacionados:** 2.

**Esperado:** O cadastro repetido deve produzir erro no campo CPF e preservar as contagens de usuário/perfil.

**Observado:** A tentativa retorna 302, e o teste de persistência identifica o segundo cadastro. O form compara o CPF recebido com o valor armazenado sem reconciliar máscara e formato numérico.

**Encaminhamento:** Normalizar CPF antes de consultar e persistir; tratar registros legados nos dois formatos. Manter a regressão com criação real e adicionar unidade específica de clean_cpf.

**Reprodução:** `apps.user.tests.functional.test_contas.AccountsHTTPTests.test_volunteer_invalid_v02`. [Código do teste](../apps/user/tests/functional/test_contas.py#L299).

Outros métodos do mesmo grupo:

- `apps.user.tests.functional.test_contas.CadastroPersistenciaTests.test_cadastro_volunteer_V02`.

### A02 — DELETE de evento sem CSRF válido causa TypeError

**Prioridade sugerida:** Alta. **Feature:** #32199 / #30581 — Proteção de mutações e exclusão de evento. **Métodos com falha relacionados:** 1.

**Esperado:** Recusar a mutação com 403 e preservar o evento.

**Observado:** A aplicação lança TypeError: object of type 'NoneType' has no len(). FormMethodMiddleware copia um token ausente para HTTP_X_CSRFTOKEN como None.

**Encaminhamento:** Revisar o tratamento de token ausente no middleware e a ordem de processamento com CSRF. Testar ausência, token inválido e controle positivo. Esta falha demonstra tratamento incorreto, sem provar bypass de autorização.

**Reprodução:** `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_csrf_delete_event`. [Código do teste](../apps/core/tests/functional/test_geral.py#L158).

### A03 — Excluir evento com inscritos retorna erro interno

**Prioridade sugerida:** Alta. **Feature:** #30581 — Exclusão de evento. **Métodos com falha relacionados:** 1.

**Esperado:** Retornar 409 com mensagem de impedimento, mantendo evento e inscrições.

**Observado:** A tentativa recebe 500 em vez de 409. A proteção relacional impede a exclusão, mas EventDelete não trata a operação protegida.

**Encaminhamento:** Revalidar inscrições no servidor e tratar o conflito. Preservar a proteção do banco e verificar explicitamente evento e inscrições após a recusa.

**Reprodução:** `apps.organization.tests.functional.test_eventos.ExclusaoEventoTests.test_retornar_409_e_preservar_evento_com_inscritos`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L582).

### A04 — Confirmação de exclusão ainda oferece liberação por checkbox

**Prioridade sugerida:** Média. **Feature:** #30581 — Exclusão de evento. **Métodos com falha relacionados:** 1.

**Esperado:** Evento com inscritos deve permanecer bloqueado para exclusão, sem opção que sugira autorizar a remoção.

**Observado:** O HTML ainda contém confirmParticipantsDeletion, incompatível com o bloqueio aprovado. A execução valida o HTML; não executa o comportamento JavaScript do checkbox.

**Encaminhamento:** Retirar a possibilidade de liberar a ação com inscritos e alinhar a confirmação ao contrato. Validar interação real quando houver cobertura de navegador.

**Reprodução:** `apps.organization.tests.functional.test_eventos.EventDeleteTestsLegado.test_delete_confirmation_with_participants_keeps_delete_blocked`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L1207).

### A05 — Edição remove a associação da organização atual

**Prioridade sugerida:** Alta. **Feature:** #30577 / #30582 — Organização do evento; referência #33365. **Métodos com falha relacionados:** 2.

**Esperado:** Alterar descrição preserva o conjunto de organizadoras, incluindo a organização autenticada.

**Observado:** Nos dois caminhos de salvamento, a organização atual desaparece do conjunto. A atualização do ModelForm aplica a seleção sem restabelecer a associação protegida.

**Encaminhamento:** Preservar explicitamente a associação atual na edição e aplicar somente alterações autorizadas nas demais. Verificar acesso ao evento depois de salvar.

**Reprodução:** `apps.organization.tests.functional.test_eventos.EdicaoEventoTests.test_preservar_organizacoes_ao_editar_descricao_continuar_editando`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L617).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.EdicaoEventoTests.test_preservar_organizacoes_ao_editar_descricao_salvar_e_sair`.

### A06 — Organização atual aparece no seletor de organizadoras

**Prioridade sugerida:** Média. **Feature:** #30577 — Cadastro/edição; referência #33376. **Métodos com falha relacionados:** 2.

**Esperado:** Omitir a própria organização das opções de criação e edição, mantendo seu vínculo automaticamente.

**Observado:** O ID da organização atual aparece nas opções do formulário nos dois fluxos.

**Encaminhamento:** Passar o ator ao formulário e filtrar as opções; combinar com a proteção do vínculo descrita no achado anterior.

**Reprodução:** `apps.organization.tests.functional.test_eventos.CadastroEventoTests.test_omitir_organizacao_atual_e_preservar_vinculo_na_criacao`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L834).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.CadastroEventoTests.test_omitir_organizacao_atual_e_preservar_vinculo_na_edicao`.

### A07 — Inscrição em evento encerrado é aceita

**Prioridade sugerida:** Alta. **Feature:** #30541 — Inscrição em evento. **Métodos com falha relacionados:** 1.

**Esperado:** Recusar com 409 quando agora é igual ou posterior ao término do evento, sem nova inscrição.

**Observado:** O POST retorna 302. A view verifica repetição e capacidade, mas não aplica a restrição temporal aprovada.

**Encaminhamento:** Revalidar o término dentro da transação, usando o mesmo cálculo de estado da listagem/detalhes. Incluir fronteiras de término e preservação das vagas.

**Reprodução:** `apps.volunteer.tests.functional.test_inscricoes.InscricaoTests.test_recusar_inscricao_em_evento_encerrado`. [Código do teste](../apps/volunteer/tests/functional/test_inscricoes.py#L200).

### A08 — Credenciamento fora da janela permitida

**Prioridade sugerida:** Alta. **Feature:** #32616 — Credenciamento. **Métodos com falha relacionados:** 3.

**Esperado:** Permitir registro somente no intervalo [início, término); antes do início e no término ou depois, retornar 409 sem presença.

**Observado:** Os três casos fora da janela recebem 302 em vez de 409.

**Encaminhamento:** Aplicar a janela no POST antes de gravar e preservar as verificações de organizadora, inscrição e flag. Exercitar instante anterior, início, término−1s, término e término+1s.

**Reprodução:** `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_validar_janela_temporal_antes_do_inicio`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L668).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_validar_janela_temporal_apos_termino`.
- `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_validar_janela_temporal_no_termino`.

### A09 — Credenciar voluntário sem inscrição gera 500

**Prioridade sugerida:** Alta. **Feature:** #32616 — Credenciamento. **Métodos com falha relacionados:** 1.

**Esperado:** Retornar 404 e não registrar presença quando o voluntário não tem inscrição naquele evento.

**Observado:** A aplicação retorna 500 em vez de 404 ao resolver a inscrição ausente.

**Encaminhamento:** Resolver a inscrição pelo par evento/voluntário com resposta de recurso ausente; não validar apenas as duas entidades isoladamente.

**Reprodução:** `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_recusar_credenciamento_alvo_sem_inscricao`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L660).

### A10 — Repetir credenciamento sobrescreve o primeiro horário

**Prioridade sugerida:** Média. **Feature:** #32616 — Credenciamento. **Métodos com falha relacionados:** 1.

**Esperado:** Uma nova confirmação deve informar já credenciado e manter o instante original.

**Observado:** O segundo POST muda showed_up_at para o novo instante controlado.

**Encaminhamento:** Tornar a confirmação idempotente e registrar horário somente quando ainda estiver vazio. Verificar o primeiro instante após repetir.

**Reprodução:** `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_preservar_primeiro_instante_ao_repetir_confirmacao`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L692).

### A11 — Parâmetros inválidos de consulta não recebem tratamento uniforme

**Prioridade sugerida:** Média. **Feature:** #30538 — Listagem e filtros de eventos. **Métodos com falha relacionados:** 4.

**Esperado:** Data inválida, duração não inteira/negativa e operador inválido devem retornar 400, sem erro interno.

**Observado:** Data inválida e duração não inteira retornam 500; duração negativa e operador inválido retornam 200.

**Encaminhamento:** Validar parâmetros antes de construir a consulta, com erros previsíveis. Separar testes da validação de entrada das consultas integradas.

**Reprodução:** `apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_tratar_parametro_data_invalida`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L791).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_tratar_parametro_duracao_nao_inteira`.
- `apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_tratar_parametro_duracao_negativa`.
- `apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_tratar_parametro_operador_invalido`.

### A12 — Detalhes encerram o evento antes do término

**Prioridade sugerida:** Média. **Feature:** #30538 / #30540 — Estado temporal. **Métodos com falha relacionados:** 1.

**Esperado:** Um segundo antes do término o evento continua aberto/em andamento.

**Observado:** O detalhe indica encerrado. O cálculo usa o início, enquanto a regra aprovada usa início + duração.

**Encaminhamento:** Centralizar o cálculo do término e reutilizá-lo em detalhes, filtros e mutações. Adicionar unidades da regra temporal sem reproduzir condições diferentes em cada teste.

**Reprodução:** `apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_classificar_estado_temporal_um_segundo_antes_do_termino`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L779).

### A13 — Lista inicial inclui eventos encerrados

**Prioridade sugerida:** Média. **Feature:** #30538 — Listagem de eventos. **Métodos com falha relacionados:** 2.

**Esperado:** Sem filtro explícito, listar somente futuros e em andamento; encerrados aparecem pelo filtro correspondente.

**Observado:** Os dois testes identificam evento encerrado na lista inicial.

**Encaminhamento:** Aplicar o filtro padrão no servidor e distinguir ausência de filtro da escolha explícita Todos; preservar os demais filtros e ordenação.

**Reprodução:** `apps.organization.tests.functional.test_eventos.EventListTestsLegado.test_event_list_displays_active_events_with_basic_information`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L1064).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_listar_somente_futuros_e_em_andamento`.

### A14 — Cards não mostram o nome da organização

**Prioridade sugerida:** Média. **Feature:** #30538 / #30579 — Lista geral e Meus eventos. **Métodos com falha relacionados:** 2.

**Esperado:** Os dados básicos do card incluem a organização correta.

**Observado:** Casa Amiga não aparece no card nas duas listagens.

**Encaminhamento:** Renderizar os nomes associados ao evento e testar isolamento. A consulta deve carregar as relações necessárias para evitar crescimento de consultas por card.

**Reprodução:** `apps.organization.tests.functional.test_eventos.ListagemEventosTests.test_mostrar_nome_data_local_e_organizacao`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L815).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.MeusEventosTests.test_mostrar_nome_data_local_e_organizacao`.

### A15 — Salvar novo evento redireciona ao destino incorreto

**Prioridade sugerida:** Média. **Feature:** #30577 — Cadastro de evento; CA #32130. **Métodos com falha relacionados:** 2.

**Esperado:** Salvar e sair da criação deve levar a Meus eventos.

**Observado:** Os dois testes recebem os detalhes do evento recém-criado.

**Encaminhamento:** Distinguir criação de edição no destino de saída, preservando os caminhos continuar criando e continuar editando.

**Reprodução:** `apps.organization.tests.functional.test_eventos.CadastroEventoTests.test_salvar_e_sair_para_meus_eventos`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L850).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.EventSaveTestsLegado.test_create_event_save_and_exit_redirects_to_my_events`.

### A16 — Detalhes não informam a presença do próprio voluntário

**Prioridade sugerida:** Média. **Feature:** #32616 / #30540 — Presença; referência #33378. **Métodos com falha relacionados:** 3.

**Esperado:** Mostrar o estado da inscrição do ator, antes/depois do credenciamento, sem usar a presença de outra pessoa.

**Observado:** Os três estados esperados não são encontrados nos detalhes, inclusive quando apenas outro voluntário está credenciado.

**Encaminhamento:** Consultar a inscrição do usuário autenticado e apresentar seu estado. Preservar os controles de isolamento entre Clara e João.

**Reprodução:** `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_com_presenca_propria`. [Código do teste](../apps/organization/tests/functional/test_eventos.py#L648).

Outros métodos do mesmo grupo:

- `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_sem_presenca`.
- `apps.organization.tests.functional.test_eventos.CredenciamentoTests.test_mostrar_presenca_do_proprio_voluntario_nos_detalhes_somente_outro_credenciado`.

### A17 — Voluntário acessa Meus eventos de organização

**Prioridade sugerida:** Média. **Feature:** #32200 / #30579 — Proteção por perfil. **Métodos com falha relacionados:** 1.

**Esperado:** Rota específica de organização deve recusar voluntário com 403.

**Observado:** O GET retorna 200. O teste comprova a ausência da recusa por perfil; não demonstra vazamento de eventos de terceiros.

**Encaminhamento:** Aplicar o requisito de organização à rota e manter o filtro por vínculo. Verificar o conteúdo separadamente do código de status.

**Reprodução:** `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_role_event_list_my_events_get`. [Código do teste](../apps/core/tests/functional/test_geral.py#L130).

### A18 — Rotas administrativas redirecionam ao login comum

**Prioridade sugerida:** Revisar contrato de navegação. **Feature:** #32199 — Proteção de rotas privadas. **Métodos com falha relacionados:** 18.

**Esperado:** O teste exige login do admin para as rotas administrativas protegidas.

**Observado:** As rotas continuam bloqueadas, mas redirecionam para /user/login/ em vez de /admin/login/. São repetições por rota, verbo e dois CAs; não representam acessos administrativos concedidos.

**Encaminhamento:** Confirmar se o destino específico do admin permanece parte do contrato. Se permanecer, alinhar middleware/URLs; se a fonte exige apenas autenticação, ajustar essa expectativa por decisão explícita, mantendo asserções de recusa e preservação de dados.

**Reprodução:** `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_add_get`. [Código do teste](../apps/core/tests/functional/test_geral.py#L88).

Outros métodos do mesmo grupo:

- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_add_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_change_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_change_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_changelist_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_changelist_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_delete_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_delete_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_admin_user_user_history_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_add_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_add_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_change_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_change_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_changelist_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_changelist_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_delete_get`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_delete_post`.
- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_admin_user_user_history_get`.

### A19 — Geração/envio explícito de QRCode não implementado

**Prioridade sugerida:** Alta. **Feature:** #32616 / #32199 — QRCode e proteção da nova mutação. **Métodos com falha relacionados:** 9.

**Esperado:** POST autorizado gera o código da inscrição e envia PNG ao próprio e-mail uma vez por ação; consulta/recarga não envia. Negativos devem recusar a mutação sem envio.

**Observado:** A rota volunteer:qrcode_generate não existe. As falhas ocorrem tanto nas verificações de geração/envio quanto no inventário de acesso anônimo.

**Encaminhamento:** Implementar o contrato explícito aprovado, incluindo autorização, flag, inscrição, PNG e envio locmem nos testes. Só então as verificações que param no reverse poderão validar respostas e ausência de e-mails indevidos.

**Reprodução:** `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32202_volunteer_qrcode_generate_post`. [Código do teste](../apps/core/tests/functional/test_geral.py#L88).

Outros métodos do mesmo grupo:

- `apps.core.tests.functional.test_geral.GeneralHTTPTests.test_ca32206_volunteer_qrcode_generate_post`.
- `apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_enviar_png_ao_proprio_email_uma_vez_por_acao`.
- `apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_gerar_codigo_da_inscricao_correta`.
- `apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_recusar_consulta_e_geracao_anonimo`.
- `apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_recusar_consulta_e_geracao_credenciamento_desativado`.
- `apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_recusar_consulta_e_geracao_evento_inexistente`.
- `apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_recusar_consulta_e_geracao_organizacao`.
- `apps.volunteer.tests.functional.test_inscricoes.QRCodeTests.test_recusar_consulta_e_geracao_voluntario_sem_inscricao`.

## Melhorias na estratégia de testes

| Área | Melhoria proposta | Como verificar o benefício |
| --- | --- | --- |
| Regras isoladas | Concentrar unidades em normalização de CPF, cálculo do término, regras de permissão e idempotência; manter HTTP para fluxos com banco e sessão. Evitar copiar a implementação dentro do teste. | Cobrir as duas saídas de cada decisão e fronteiras temporais; uma alteração errada na regra deve fazer a unidade falhar. |
| Métrica de cobertura | Medir apenas a execução unitária sobre Python dos apps, incluindo o comando de população; excluir testes e migrações. Reportar linhas e ramos separadamente. Imports/configuração do Django também executam linhas. | Usar linhas executadas/linhas executáveis e ramos executados/ramos possíveis; não interpretar importação de uma classe como validação de suas regras. |
| Comando de dados | Os geradores de CPF/CNPJ em popular_banco não são exercitados pelos unitários. Avaliar unidades dos dígitos verificadores e validação dos documentos gerados; testar persistência do comando separadamente. | Documentos gerados passam na validação e casos conhecidos têm dígitos esperados; dados de desenvolvimento não entram na medição como se estivessem testados. |
| Contratos de interface | Decidir se continuam os requisitos visuais nas specs. Se continuarem, implementar os fluxos com navegador dentro de functional; se foram retirados, atualizar explicitamente as specs e o denominador. | Modal, cancelamento sem POST, contadores assíncronos, responsividade e QRCode são verificados em interação real, ou removidos do escopo por decisão registrada. |
| Rastreabilidade | Manter ID de caso/variação nos testes e registrar quais critérios as asserções realmente comprovam. Duas verificações de proteção privada repetem a mesma matriz; compartilhar ou consolidar casos idênticos preservando ambos os CAs. | A cobertura por feature indica presença de teste e extensão parcial/completa; não multiplica aprovação por quantidade de vínculos nem por métodos duplicados. |
| Validação da suíte | Adicionar controles positivos aos negativos e verificar os efeitos no banco antes de encerrar o teste. Revisar seletores/textos para distinguir mensagem equivalente de informação ausente. | Um 403, 404 ou 500 causado por fixture/rota inexistente não é confundido com a recusa correta da operação. |
| Automação contínua | Executar as tags unit e functional separadamente em CI, guardar diagnóstico das falhas e estabelecer uma meta de cobertura a partir da baseline atual. | Regressões novas ficam distinguíveis dos desvios já conhecidos; a meta não melhora pela exclusão silenciosa de código ou por expectedFailure em bugs ativos. |
| Documentação | Atualizar o inventário histórico em tests-specs/unitarios/existentes.md: ele ainda descreve a organização anterior e aponta para arquivos removidos, como apps/user/tests.py. O código atual separa unit e functional e cria métodos também por factories. | Inventário derivado da descoberta real do Django, links válidos e ausência de soma entre contagens antigas e atuais. |

## Critério usado para a cobertura funcional

O denominador de features é o conjunto de IDs distintos das specs funcionais; a mesma feature nas duas sprints conta uma vez. A US #32648 permanece como referência sem sprint. Features exclusivamente de infraestrutura não entram nesse denominador funcional.

Ter pelo menos um cenário HTTP é uma medida de alcance, não de aprovação integral. Para itens de automação, a chave é caso + variação + camada; desdobramentos de rotas/verbos e variações como V07-truncado são agregados à variação prevista, sem multiplicar o total. Uma falha em qualquer desdobramento torna o item agregado Falhou. Teste executado com falha ainda demonstra existência de automação.

Há métodos adicionais sem ID formal ou com IDs de segurança fora do catálogo das specs. Eles contam na quantidade de testes descoberta, mas não são usados para inventar cobertura de outro requisito. Não foi atribuída cobertura de navegador aos testes HTTP. O smoke de inicialização usa check e Client, portanto não prova um servidor real escutando nem a inicialização no navegador.

## Reprodução da análise

Executar a partir da raiz; os comandos de teste usam o banco temporário do Django, sem alterar db.sqlite3 de desenvolvimento:

```bash
.venv/bin/python manage.py test apps --tag=unit --noinput --verbosity 2
.venv/bin/python manage.py test apps --tag=functional --noinput --verbosity 2
```

Para reproduzir um achado individual, substituir a categoria pelo ID completo do método listado no achado. O código de saída da suíte funcional permanece diferente de zero enquanto existirem falhas.

Para cobertura, criar uma configuração temporária em `/tmp/voluntree-coverage.ini`:

```ini
[run]
branch = True
source = apps
omit =
    */tests/*
    */migrations/*

[report]
include_namespace_packages = True
```

A opção de namespace deve estar ativa antes da execução para incluir também diretórios sem __init__.py, como management/commands. Executar:

```bash
COVERAGE_FILE=/tmp/voluntree-unit.coverage .venv/bin/python -m coverage run --rcfile=/tmp/voluntree-coverage.ini manage.py test apps --tag=unit --noinput
COVERAGE_FILE=/tmp/voluntree-unit.coverage .venv/bin/python -m coverage json --rcfile=/tmp/voluntree-coverage.ini -o /tmp/voluntree-unit-coverage.json
```

No JSON do coverage.py, usar percent_statements_covered para linhas e percent_branches_covered para ramos. Com branch=True, percent_covered combina as duas medidas. O escopo não inclui bibliotecas, migrações, testes, HTML, JavaScript ou config fora de apps.

Os relatórios anteriores em sprint-1.md/sprint-2.md são históricos; esta análise não altera suas datas, logs ou imagens. Nenhuma evidência visual antiga foi apresentada como uma execução nova.
