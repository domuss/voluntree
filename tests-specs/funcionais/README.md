# Especificações de testes funcionais

**Não é um teste por feature.** A unidade de teste é um cenário com objetivo, dados, ações e resultados esperados verificáveis. Uma feature normalmente precisa de vários cenários. Um cenário também pode atravessar várias features quando o objetivo é verificar sua integração em uma jornada do usuário.

| Organização | Exemplo neste projeto | O que verifica |
| --- | --- | --- |
| Vários cenários para uma feature | Inscrever: sucesso, confirmação cancelada, inscrição repetida, evento lotado e evento encerrado | Regras e exceções da inscrição |
| Um cenário cobrindo vários CAs | Excluir o próprio post, confirmar remoção e retornar ao feed | CAs #32400/#32403/#32405, sem repetir o mesmo teste três vezes |
| Uma jornada atravessando features | Criar evento → inscrever → gerar QRCode → credenciar → consultar presença | Compatibilidade entre os fluxos e perfis |
| Variações do mesmo procedimento | Ordenar por título/data/duração/vagas em sentidos diferentes | Uma SPEC com dados e resultados diferentes por execução |

## O que está especificado

Os arquivos por feature nas sprints organizam os requisitos e os cenários focados. Cada caso informa seu identificador, pré-condições, passos, resultados esperados, contrato HTTP e camadas aplicáveis. Um arquivo ou classe de testes é só uma organização de código: pode conter vários métodos e não define quantas features foram cobertas.

As [jornadas transversais](sprint-2/jornadas-transversais.md) são quatro testes de navegador adicionais:

| Jornada | Sequência | Features verificadas |
| --- | --- | --- |
| JOR-01 — Gestão do evento | Criar → Meus eventos → detalhes → alterar → buscar a descrição atualizada | Cadastro, eventos próprios, detalhes, alteração, busca e listagem |
| JOR-02 — Participação | Selecionar evento → confirmar inscrição → Minhas inscrições → cancelar → conferir vagas restauradas | Listagem, detalhes, inscrição, inscrições próprias e cancelamento |
| JOR-03 — Presença | Organização cria evento → voluntário se inscreve → recebe QRCode → organização lê/confirma → voluntário vê presença | Cadastro, inscrição, credenciamento/QRCode e detalhes |
| JOR-04 — Feed | Publicar → outra pessoa vê/segue o autor → curte/descurte → autor exclui | Cadastro de post, feed, seguir conta, curtida e exclusão |

As quatro jornadas pertencem ao plano de regressão da sprint 2 e reutilizam comportamentos entregues na sprint 1. Isso não move US entre sprints. Cada jornada declara no próprio caso todas as features e US verificadas.

## Fluxo de uma feature e jornada completa se complementam

Um teste focado de inscrição pode preparar um evento por factory, entrar como Clara e verificar uma única operação. Ele não precisa criar o evento pela interface nem repetir o cadastro/login em todos os casos.

Já a jornada de presença cria o evento pela interface, realiza inscrição em outro contexto, gera/lê o QRCode e termina verificando presença. Nesse caso, criar evento, inscrever e credenciar são partes verificadas do objetivo. Uma quebra na passagem de dados entre elas pode aparecer mesmo quando os testes focados passam.

Usar uma feature durante a preparação não significa validá-la. Por exemplo, obter uma sessão por helper não é cobertura do login. Para listar uma feature como verificada, a jornada precisa ter um resultado esperado sobre seu comportamento, não apenas executá-la sem asserção.

Manter poucos fluxos completos representativos e os cenários focados de regras, limites e permissões. Fazer tudo em uma jornada enorme torna a falha difícil de localizar e impede avaliar os passos posteriores. Fazer apenas jornadas de sucesso deixa de cobrir lotação, acesso indevido, duplicidade e erros de entrada.

## HTTP e navegador

Teste funcional descreve o comportamento observado. No plano deste projeto há duas formas de automatizá-lo:

- **HTTP:** cliente Django verifica método, autenticação, CSRF, resposta, redirecionamento e persistência. É adequado para negar operação de outra organização, não duplicar inscrição ou rejeitar alvo inválido.
- **Navegador:** executa interface e JavaScript reais. É necessário para confirmar modal, botão/contador, layout responsivo e leitura de QRCode. As quatro jornadas usam essa camada.

O mesmo cenário pode ter testes complementares HTTP e de navegador. Isso não significa um novo requisito: cada caso explicita a camada para evitar confundir suas garantias. Teste unitário/componente tem outra responsabilidade: valida uma regra focal, como um formulário ou a propriedade de vagas disponíveis, sem comprovar a jornada inteira.

## Registro da execução

Usar a chave **caso + variação + camada** para cada execução de automação. A jornada JOR-03 é uma execução, embora verifique quatro features. Não gerar quatro Passou para um único teste só porque ele aparece em quatro linhas de rastreabilidade.

A identificação da feature/US organiza os cenários focados; a seção Features verificadas/US registra os vínculos completos das jornadas. Um resumo por feature pode apontar a mesma jornada em mais de uma feature; a soma desses resumos não representa o total único da suíte.

Se a jornada falhar ao gerar o QRCode, registrar o caso como Falhou e o passo correspondente. Credenciamento e consulta final de presença ainda não foram avaliados por aquela execução. Os testes focados dessas features continuam fornecendo evidência independente.

Registrar ID, variação, camada, features/US, resultado esperado/observado, status, evidência e passo da falha. Estados: Passou, Falhou, Bloqueado e Não executado. Todos os cenários novos permanecem Não executados até implementar e executar a automação.

## Escopo

O plano das Sprints 1 e 2 e a referência sem sprint somam **148 casos funcionais**, com **325 itens ao contar variações** e coberturas complementares HTTP/navegador. Sprint 1: 63 casos/88 itens; Sprint 2: 82 casos/229 itens; referência sem sprint #32648: 3 casos/8 itens. Os quatro casos exclusivamente de infraestrutura ficam em [unitários](../unitarios/README.md#infraestrutura). US #31117/#31119/#31122 continuam movidas para próxima sprint; CAs #32185–#32187 continuam na Sprint 3.

O [plano da Sprint 3](sprint-3/README.md) inclui Pix e QR Code na entrega de Davi, além das especificações de Arthur, Mariana e Clara. Os contratos ficam nas respectivas especificações.

## Rotas HTTP

Usar PKs/slugs das fixtures; a rota nova de geração/envio de QRCode continua como alvo a implementar.

| Rota | Padrão | Métodos | Perfil | Situação |
| --- | --- | --- | --- | --- |
| admin:index | admin/ | GET | Staff/superuser e permissões administrativas | Implementada na baseline local |
| admin:login | admin/login/ | GET/POST | Público | Implementada na baseline local |
| admin:logout | admin/logout/ | POST | Staff/superuser e permissões administrativas | Implementada na baseline local |
| admin:user_user_changelist | admin/user/user/ | GET/POST | Staff/superuser e permissões administrativas | Implementada na baseline local |
| admin:user_user_add | admin/user/user/add/ | GET/POST | Staff/superuser e permissões administrativas | Implementada na baseline local |
| admin:user_user_history | admin/user/user/<path:object_id>/history/ | GET | Staff/superuser e permissões administrativas | Implementada na baseline local |
| admin:user_user_delete | admin/user/user/<path:object_id>/delete/ | GET/POST | Staff/superuser e permissões administrativas | Implementada na baseline local |
| admin:user_user_change | admin/user/user/<path:object_id>/change/ | GET/POST | Staff/superuser e permissões administrativas | Implementada na baseline local |
| user:login | user/login/ | GET/POST | Público | Implementada na baseline local |
| user:logout | user/logout/ | POST | Usuário autenticado | Implementada na baseline local |
| user:signup_volunteer | user/signup/voluntario/ | GET/POST | Público | Implementada na baseline local |
| user:signup_organization | user/signup/ong/ | GET/POST | Público | Implementada na baseline local |
| social:feed | feed/ | GET/POST | Usuário autenticado | Implementada na baseline local |
| social:delete_post | post/<int:pk>/delete/ | POST | Usuário autenticado | Implementada na baseline local |
| core:home | Raiz | GET | Usuário autenticado | Implementada na baseline local |
| event:list_events | event/list/ | GET | Usuário autenticado | Implementada na baseline local |
| event:list_my_events | event/list/my | GET | Usuário autenticado | Implementada na baseline local |
| event:create_event | event/create/ | GET/POST | Organização; exigir vínculo quando há evento | Implementada na baseline local |
| event:delete_event | event/<slug:slug>/delete/ | GET/POST(_method=DELETE)/DELETE | Organização; exigir vínculo quando há evento | Implementada na baseline local |
| event:edit_event | event/<slug:slug>/edit/ | GET/POST | Organização; exigir vínculo quando há evento | Implementada na baseline local |
| event:event_details | event/<slug:slug>/details/ | GET | Usuário autenticado | Implementada na baseline local |
| event:checked_in | event/<slug:event_slug>/checked-in/ | GET | Organização; exigir vínculo quando há evento | Implementada na baseline local |
| event:check_in | event/<slug:event_slug>/check-in/<int:volunteer_pk> | GET/POST | Organização; exigir vínculo quando há evento | Implementada na baseline local |
| volunteer:subscribe | volunteer/<slug:slug>/subscribe | POST | Voluntário | Implementada na baseline local |
| volunteer:unsubscribe | volunteer/<slug:slug>/unsubscribe | POST | Voluntário | Implementada na baseline local |
| volunteer:mySubscriptions | volunteer/mySubscriptions | GET | Voluntário | Implementada na baseline local |
| volunteer:qrcode | volunteer/<slug:event_slug>/qrcode | GET | Voluntário | Implementada na baseline local |
| event:event_volunteers | event/<slug:slug>/volunteers/ | GET | Organização vinculada ao evento | Implementada no merge 85375e5 |
| volunteer:qrcode_generate | volunteer/<slug:event_slug>/qrcode/generate | POST | Voluntário inscrito; flag ativa | Contrato novo definido; implementação prevista |
| user:profile | user/<int:pk>/ | GET | Usuário autenticado; alvo ativo | Implementada no merge 85375e5; conferir contratos de aceitação |
| user:follow | user/<int:pk>/follow/ | POST | Usuário autenticado; alvo ativo; impedir auto-relação | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:my_posts | posts/mine/ | GET/POST | Usuário autenticado | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:archived_posts | posts/archived/ | GET/POST | Usuário autenticado; apenas arquivo próprio | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:user_posts | users/<int:author_pk>/posts/ | GET/POST | Usuário autenticado; alvo ativo | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:post_detail | post/<int:pk>/ | GET | Usuário autenticado; arquivado só para autor | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:edit_post | post/<int:pk>/edit/ | GET/POST/PUT/PATCH | Autor; post ativo | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:archive_post | post/<int:pk>/archive/ | POST | Autor | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:add_comment | post/<int:pk>/comments/ | GET/POST | Usuário autenticado; escrita só em post ativo | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:delete_comment | comments/<int:pk>/delete/ | POST/DELETE | Autor do comentário ou do post; post ativo | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:like_post | post/<int:pk>/like/ | POST | Usuário autenticado; post ativo | Implementada no merge 85375e5; conferir contratos de aceitação |
| social:post_likes | post/<int:pk>/likes/ | GET | Usuário autenticado; arquivado só para autor | Implementada no merge 85375e5; conferir contratos de aceitação |

## autenticacao

- `user:login`: GET 200 anônimo; POST válido cria sessão e redireciona ao destino configurado. Credenciais inválidas: 200 com erro do formulário, sem sessão autenticada.
- `user:logout`: POST com CSRF; encerra sessão, redireciona ao login. Uma rota privada após logout deve redirecionar ao login. Não implementar logout por GET apenas para satisfazer um teste.
- `user:signup_volunteer`, `user:signup_organization` e `admin:login` são públicos. O login e os cadastros normais de usuário autenticado podem redirecioná-lo conforme o comportamento de AnonymousRequiredMixin/LoginView; não pressupor formulário público visível após autenticar.

## cadastros

Payload comum: `name`, `email`, `username`, `password1`, `password2`; voluntário acrescenta `cpf`, organização acrescenta `cnpj`. Usar dados NOVO. Form válido cria User com senha em hash e exatamente um perfil; cadastro público autentica o usuário e redireciona à home, cujo destino final é a lista de eventos. Form inválido: HTTP 200 com erros nos campos e nenhuma persistência parcial. Não comparar a frase exata de mensagens da biblioteca quando basta verificar o campo e a mensagem renderizada.

Unicidade de e-mail ignora maiúsculas/minúsculas nos forms atuais. CPF/CNPJ são validados e comparados normalizados. Nos negativos, declarar o valor e o campo esperado; não validar dois campos diferentes com uma única asserção genérica de “houve erro”.

## admin

Usar `admin:user_user_changelist`, `admin:user_user_change` e `admin:user_user_add`, com PK real da fixture. Ações `deactivate_users`/`reactivate_users` usam POST, `action`, `_selected_action` e confirmação `confirm=yes` quando aplicável. O primeiro POST de desativação não muda o usuário; confirmação muda somente o conjunto selecionado. `select_across` e filtros preservam a seleção.

Sem permissão de alteração não é permitido desativar. Exclusão física fica indisponível; tentativa direta preserva User e perfil. Reativar restaura autenticação; desativar impede novo login e acesso da sessão anterior. CAs #32185–#32187 continuam da sprint 3 e não são incorporados à aceitação 1/2 só porque a automação atual os verifica.

## eventos_listagem

Rotas: `event:list_events`, `event:list_my_events` e `core:home`. GET autenticado resulta em 200 no destino final. `core:home` pode retornar 302 para a lista; seguir e conferir a cadeia. Meus eventos filtra sempre por organizadora autenticada, inclusive junto com busca/ordenação.

Parâmetros e comportamento:

| Entrada | Contrato |
| --- | --- |
| ausência de `open` na lista geral | Somente abertos, conforme D11 |
| `open=true` | Aberto enquanto agora < event_date + duration horas |
| `open=false` | Encerrado a partir do término, inclusive |
| `open=` explícito | Todos os estados; escolha Todos na interface |
| ausência de `open` em Meus eventos | Todos os estados dos eventos próprios |
| `q` | Correspondência parcial no título OU descrição; outros filtros combinam por AND |
| `order_by` | title, event_date, duration ou spots; desconhecido usa title |
| `order` | vazio/crescente ou `-`/decrescente; operador inválido retorna 400 |
| `event_date_e`, `_gte`, `_lte` | Data exata, a partir de ou até; comparação da data no fuso do projeto |
| `duration_gte`, `duration_lte` | Limite inferior/superior inclusivos em horas |
| data inválida ou duração não inteira/negativa | 400, sem erro interno nem mutação |
| `page` | 4 registros/página; inválida/inexistente segue a resposta 404 do paginator da baseline |

A interface oferece um operador de data e um de duração de cada vez. Os testes normais não enviam operadores mutuamente exclusivos ao mesmo tempo; combinações entre atributos diferentes são válidas. Ordenação tem dados não correlacionados; não introduzir um desempate que a fonte não define. A paginação preserva todos os parâmetros.

## eventos_detalhes

`event:event_details`, GET autenticado com slug da fixture. Resposta 200 com dados do evento e `remaining_spots = spots − count(subscriptions)`; slug inexistente 404. Estado aberto/encerrado deve usar o término em toda a interface. Links de gestão só para uma organizadora do evento. Ações de voluntário não aparecem para organização nem usuário sem perfil. Há retorno à listagem. As informações exigidas pelo CA incluem data, horário, local, vagas e organização correta.

## eventos_gestao

`event:create_event` e `event:edit_event`: organização autenticada; evento de outra organização retorna 404 no GET e no POST, sem mutação. Payload: `title`, `description`, `local`, `spots`, `event_date`, `duration`, `organizers` (lista de IDs das outras organizadoras), `continue_editing`, `create_more`, `check_in_activated`. Booleanos são campos de formulário; `event_date` usa formato local indicado nas fixtures.

- Salvar e sair na criação: ambos os flags de continuação falsos; 302 para `event:list_my_events` (D04).
- Salvar e continuar criando: `create_more=True`, `continue_editing=False`; 302 para `event:create_event`, formulário vazio e evento anterior salvo.
- Salvar e sair na edição: flags falsos; 302 para os detalhes do evento salvo.
- Salvar e continuar editando: `continue_editing=True`, `create_more=False`; 302 para edição do mesmo evento.
- Mudança de título pode mudar slug; fazer refresh do objeto e usar seu slug atualizado, sem reaproveitar a URL antiga na asserção de destino.
- Form inválido: 200 com erro de campo, sem nova gravação. Data de criação passada é inválida; edições de evento encerrado não são usadas como controle positivo do form de data futura.
- D13: retirar a organização autenticada das opções; adicionar na criação, preservar sua associação na edição e aplicar somente as mudanças explícitas nas demais. Um POST de outra organização não ganha acesso por incluir seu próprio ID na lista.

## eventos_exclusao

Abrir o modal não remove dados; cancelar também não. Um evento sem inscrições é excluído somente após confirmação. Transporte do formulário segue o contrato atual: POST com `_method=DELETE` e CSRF, convertido pelo middleware em DELETE; o método DELETE direto também deve respeitar autorização e regra de inscrições.

Organizadora não vinculada: 404. Perfil incorreto: 403. Com qualquer inscrição: **409**, mensagem de impedimento e preservação de evento/inscrições. Sem inscrição e com autorização: remoção e 302 para a home/listagem; seguir a cadeia até a lista. Não aceitar um erro de integridade não tratado com 500 como bloqueio correto.

O diálogo deve ser identificável por role/nome, conter título do evento e contagem de inscritos, permitir Cancelar e só habilitar a ação de excluir quando não houver inscritos. A página própria existente não substitui o modal aprovado em D05.

## inscricoes

`volunteer:subscribe` e `volunteer:unsubscribe` são POST de voluntário autenticado com slug do evento. D12 exige confirmação na interface antes de gravar; cancelar o diálogo não pode enviar mutação. No servidor, revalidar capacidade, estado temporal e usuário.

Inscrição válida: exatamente uma Subscription da pessoa para o evento e 302 aos detalhes. Repetição: continua uma inscrição e há feedback de já inscrito. Sem vagas: não grava, informa falta de vagas e retorna aos detalhes. Evento encerrado: 409 e não grava. GET nessas operações: 405. Cancelamento remove somente a inscrição do usuário, libera uma vaga e retorna a `volunteer:mySubscriptions` (D21); sem inscrição, informar o estado sem remover vínculos de terceiros. A confirmação de cancelamento atual usa `confirm()` nativo em Minhas inscrições e nos detalhes; o teste de navegador deve cancelar/aceitar esse diálogo e conferir ausência/presença do POST.

`volunteer:mySubscriptions`, GET: apenas inscrições do voluntário; estado vazio informativo; paginação da baseline em 10 itens. O teste de isolamento precisa de uma inscrição de outra pessoa. Se houver presença já registrada, os cenários de cancelamento deste plano usam inscrições sem presença; não inferir uma política de cancelamento pós-credenciamento que a fonte não definiu.

## posts

`social:feed`: GET lista e POST publica; `social:delete_post` só POST. Post tem autor autenticado, title 1–150 e content 1–1000 após remover espaços nas bordas. Vazio/espaços são inválidos. Data automática deve estar dentro do intervalo controlado do teste. Feed mostra título/autor/conteúdo/data, ordem do mais recente ao mais antigo e mensagem quando vazio.

Publicação inválida retorna 200 com erro; não cria post. Publicação/exclusão válidas redirecionam ao feed. Somente autor exclui; outro usuário 404 sem remover; GET de exclusão 405. A confirmação de exclusão de post usa o diálogo atual do navegador, cuja resposta deve ser controlada no teste de navegador. Essa confirmação é diferente do modal de evento decidido em D05.

## participantes

`event:event_volunteers`, GET `event/<slug>/volunteers/`, agora implementada por `EventVolunteerList`. Somente organizadora vinculada, com nome de cada voluntário, isolamento por evento e mensagem vazia; independe de a flag de credenciamento estar ativa. O link Ver voluntários está nos detalhes do evento. Não usar exclusivamente a tela de check-in, que exige a flag, para provar essa US. Sem perfil 403; outra organizadora sem vínculo 404. A ordenação atual é nome/PK; ela é um detalhe técnico, não um novo CA.

## organizadores

Usar `event:event_details` e a seção de organizadoras, GET autenticado. Somente organizações do evento, nomes corretos e mensagem quando não há vínculos. Evento sem organizadora pode ser montado diretamente pela fixture; não mudar o fluxo normal de criação para permitir esse dado de teste.

## qrcode

`volunteer:qrcode`, GET existente: consulta/renderização do código, sem envio de e-mail ou alteração de presença. Contrato novo: `volunteer:qrcode_generate`, POST em `volunteer/<event_slug>/qrcode/generate`, autoriza inscrição/flag, gera o PNG, envia uma mensagem ao próprio voluntário e redireciona ao GET de consulta. A ação inicial e Gerar novamente usam essa mutação explícita; reload do GET não repete envio. D06/D16 definem conteúdo e momento do envio.

O payload do QRCode é a URL absoluta de `event:check_in` para o evento e voluntário corretos, no host/porta atuais. PNG e código exibido decodificam para o mesmo payload. Não comparar bytes de duas renderizações de imagem como se isso provasse equivalência de conteúdo. Fonte do e-mail é locmem no teste; nenhum teste entrega e-mail fora do ambiente.

Anônimo 302/login; organização 403; voluntário sem inscrição, evento inexistente ou flag desativada 404; tentativas recusadas não enviam e-mail. As mutações exigem CSRF. Falha do gerador no navegador deve encerrar o loading, exibir mensagem e permitir tentar de novo.

## credenciamento

`event:checked_in` lista inscrições do evento para sua organizadora com flag ativa. `event:check_in` usa event_slug e volunteer_pk, mas precisa resolver a inscrição daquele voluntário **nesse evento**, não apenas a existência das entidades isoladas.

GET autorizado mostra dados para confirmação; POST registra presença somente em **[início, término)**. Fora da janela, 409 com informação e nenhuma presença; antes do início ou no término exato não pode confirmar. Perfil errado 403; outra organizadora, ausência de inscrição ou flag desativada 404. Uma exceção DoesNotExist com 500 é falha.

Primeiro POST válido registra showed_up_at e redireciona à lista com feedback. Repetição dentro da janela informa já credenciado, preservando o primeiro horário. `showed_up` é False com horário nulo e True com horário preenchido (D17). O próprio voluntário vê sua confirmação nos detalhes, sem confundir presença de outra pessoa (#33378).

Câmera: QRCode válido leva à confirmação, não confirma presença automaticamente. Negação de permissão e código sem destino válido não navegam nem gravam. URL externa é recusada. Fechar o leitor encerra a captura.

## autorizacao

As rotas da aplicação estão na seção [Rotas HTTP](#rotas-http). Para cada grupo da SPEC de proteção, percorrer todas as rotas/métodos aplicáveis e preparar os argumentos com as fixtures. Em cada teste de recusa, incluir controle positivo com o perfil correto e os mesmos dados; isso evita aprovar testes que só falham por uma fixture inválida.

- Anônimo em rota privada: 302 para login, sem conteúdo protegido nem mutação. As exceções públicas são login normal/admin e cadastros.
- Usuário autenticado com perfil errado: 403.
- Organização com perfil correto, mas sem vínculo ao evento: 404.
- Mutação com perfil correto, mas CSRF ausente/inválido: 403.
- Negativo de CSRF usa `Client(enforce_csrf_checks=True)` e obtém token real no controle positivo.
- Testar visibilidade de links no navegador separadamente da recusa direta no HTTP.


## seguir

**Fonte funcional:** US #31116, CAs #32611–#32615 e tarefas #32605–#32609. Qualquer usuário autenticado pode seguir outra conta; não pode seguir a própria conta; não pode haver duplicidade; vínculo e indicador devem persistir após recarregar e iniciar nova sessão. A direção é ator → alvo, sem criar automaticamente a relação inversa.

**Binding real do merge:** `user:follow`, POST `user/<int:pk>/follow/`, seguido de 302 para `user:profile` do alvo. O PK é de `User`, não de Volunteer/Organization. Alvo ativo vem da URL e ator exclusivamente da sessão; corpo não escolhe outro ator. Sucesso cria exatamente um `Follow(follower=request.user, followed=alvo)`. Repetir a inclusão mantém um vínculo, sem alternar para deixar de seguir. A remoção do seguimento está fora desta sprint, conforme D03.

POST para si próprio: nenhum vínculo; código atual retorna 302 ao próprio perfil com mensagem de impedimento. D20 exige o comportamento do CA e não transforma HTTP 400 em requisito. Alvo inexistente/inativo: 404. Anônimo: 302 para login. GET da mutação: 405. Token CSRF é obrigatório. Controle positivo usa a mesma sessão com alvo diferente e existente.

Na interface, o link de autoria do feed abre `user:profile`; é nessa página que aparece Seguir. Após a ação, mostra Seguindo, inclusive após recarregar e novo login. Para si próprio, não oferecer a ação. Preparar um post para testar a navegação pelo autor ou abrir diretamente a conta; não exigir botão Seguir no cartão do feed nem feed filtrado por seguimento.

`apps.user.models.Follow` agora existe e possui `unique_account_follow` e `prevent_self_follow`. As especificações unitárias incluem testes dessas constraints, com banco e `transaction.atomic()` isolado para capturar `IntegrityError` sem invalidar o teste inteiro. Esses nomes são alvos reais de componente, não requisitos inventados no OpenProject. Os funcionais continuam verificando persistência, direção e apresentação.

## curtidas

**Fonte funcional:** US #32634, CAs #32643–#32646 e tarefas #32635–#32637/#32642. Um usuário autenticado pode curtir um post; a próxima ação remove sua curtida. Há no máximo um vínculo por usuário/post; o botão representa o estado do próprio usuário e o contador representa o total real do post.

**Binding real:** `social:like_post`, POST `post/<int:pk>/like/`, corpo de formulário `action=like` ou `action=unlike`. O navegador envia `FormData`, `Accept: application/json` e CSRF; sucesso retorna 200 com `{"liked": true/false, "count": total}`. Sem solicitação JSON, retorna 302 para `social:post_detail`. Não enviar JSON no corpo desta rota: o código lê `request.POST`.

Ator vem da sessão e post da URL; `PostLike(post, user)` tem constraint `unique_post_like`. Cada ação é idempotente: like/like/unlike/unlike produz 1/1/0/0 vínculos do ator. Quem alterna a ação seguinte é a interface. Isso atende ao CA de acionar novamente o botão para remover; não exigir toggle cego no servidor. Curtidas de terceiros permanecem: 2 → Clara curte → 3 → Clara descurte → 2.

Anônimo: 302/login; ação ausente/inválida: 400; post inexistente/arquivado com ação válida: 404; GET da mutação: 405; CSRF inválido: 403. Negativos não alteram vínculos nem total. A ação é validada antes da busca do post; um teste de 404 precisa enviar `action=like` válida. No navegador, o cartão atualiza contador e `aria-pressed` sem recarga e troca Curtir/Descurtir. O botão fica desabilitado durante a requisição; erro não pode ser apresentado como sucesso e deve permitir nova tentativa.

O navegador usa o script real `apps/social/static/social/interactions.js`. Reconsultar feed/detalhes para conferir persistência, sem aprovar somente a resposta JSON. Consulta de quem curtiu foi reaberta e aprovada por D22/D30, no contrato abaixo, preservando a US sem sprint.

## perfil

D23: `user:profile`, GET `user/<int:pk>/` autenticado, conta ativa. Perfil próprio mostra nome (ou username quando name vazio), @username e tipo; não inclui edição. Conferir a seção de perfil e sua ausência de e-mail/documentos/senha. Inexistente/inativo: 404; anônimo: 302/login. D23 não substitui a consulta administrativa da US #31092; seu CA continua exigindo admin.

## posts_usuario

D24: `social:user_posts` usa User PK; `social:my_posts` usa a sessão. Ambos mostram somente posts não arquivados do autor correto. Ordenação `-created_at, -pk`, 20 por página; `Paginator.get_page` usa primeira para entrada inválida e última para número fora da faixa. Identificação da conta, quantidade ativa e vazio informativo. Alvo inexistente/inativo em user_posts: 404; anônimo: 302/login. A paginação deve preservar a URL do autor.

## post_edicao

D25: `social:edit_post`, GET/POST/PUT/PATCH, somente autor e post ativo. Outro autor: 403 com mensagem; arquivado/inexistente: 404; anônimo: 302/login. PostForm aplica title 1–150 e content 1–1000 após trim; preservar autor, PK e created_at; updated_at acompanha a edição. Testar limites com os demais campos válidos.

GET HTML mostra página alternativa; GET com Accept JSON retorna 200 id/title/content para preencher modal. POST HTML válido retorna 302 ao detalhe; inválido renderiza status 400. PUT JSON substitui os dois campos e exige ambos; PATCH JSON/urlencoded preserva omitidos. PUT/PATCH válidos retornam 200 JSON; inválidos retornam 400/errors. JSON sem objeto ou malformado: 400. `_method=PATCH` do formulário usa o middleware existente. Autoria enviada no corpo é ignorada. Mutações exigem CSRF.

No navegador, usar Editar publicação no menu do próprio cartão: conferir loading, valores, Salvar alterações, Cancelar e resultado no cartão sem navegação. Cancelar não salva. Falha de carregamento/salvamento deve mostrar erro e preservar o registro; não aprovar alteração só porque o diálogo fechou. O fluxo alternativo sem JS continua verificável pela página de edição.

## post_arquivo

D26: `social:archive_post`, POST action=archive/restore, somente autor. Terceiro 403; GET 405; ação inválida 400; anônimo 302; CSRF 403. JSON retorna 200 id/archived/message. Formulário comum redireciona para Arquivadas ao arquivar e Minhas publicações ao restaurar.

Confirmar antes de aplicar; cancelar mantém estado. Arquivar preenche archived_at, preserva conteúdo/created_at/curtidas/comentários, retira de feed/listas ativas e permite consulta apenas ao autor. Autor encontra em `social:archived_posts`; outro usuário recebe 404 no detalhe/consultas. Arquivado recusa edição, curtir/descurtir, criar ou excluir comentários, inclusive pelo autor. Consultas do autor a comentários/curtidas permanecem disponíveis. Restaurar limpa archived_at e devolve post às listas ativas com relações preservadas. Não confundir arquivar com excluir fisicamente.

## comentarios_listagem

D27: `social:post_detail` e GET `social:add_comment` exibem comentários ativos do post, autor/texto/data, em ordem created_at/PK crescente, 20 ativos por página. JSON retorna count/page/num_pages/results/html. results contém apenas ativos da página; html pode incluir ancestrais de outras páginas como contexto. Contexto não entra novamente no total. Excluído com resposta ativa pode aparecer como marcador, sem seu texto antigo. Escapar conteúdo; curtidas e joins não multiplicam contagens. Anônimo 302; inexistente ou arquivado de terceiro 404.

## comentarios_criacao

D28: POST `social:add_comment`, content obrigatório 1–1000 após trim e parent_id (ou parent) opcional. Post vem da URL e autor da sessão; ignorar autoria adulterada. Comentário raiz e respostas em vários níveis foram aprovados, sem criar US/CA novos. Pai deve estar ativo e pertencer ao mesmo post; pai alheio/excluído/inexistente 404; identificador inválido 400; arquivado 404. Conteúdo inválido: 400/errors JSON ou detalhe HTML com erro. JSON malformado/sem objeto 400. Sucesso JSON 201 id/parent_id/count/page; formulário comum 302 para detalhe/página/âncora do novo comentário. Contador incrementa uma vez e indica a página correta. CSRF obrigatório.

## comentarios_exclusao

D29: POST/DELETE `social:delete_comment`, autor do comentário ou do post; terceiro 403, GET 405, inexistente/arquivado 404, anônimo 302 e CSRF 403. Confirmar antes da mutação; Cancelar preserva. Exclusão lógica limpa content e preenche deleted_at; mantém registro/parent/respostas e retira apenas um comentário ativo do contador. Repetição não reduz de novo. DELETE ou Accept JSON retorna 200 id/count; POST comum 302 ao detalhe. Sem botão para terceiros. Marcador deve preservar contexto de respostas sem revelar texto removido.

## curtidas_consulta

D30: `social:post_likes`, GET autenticado, por post visível; 20 por página, ordem -created_at/-pk, estado vazio. JSON retorna count/page/num_pages/results/html; cada resumo contém id/name/photo_url/url de publicações, sem e-mail/documentos. Nome usa username como alternativa; imagem é opcional. Navegador abre modal e pagina por JS; página HTML fornece alternativa sem JS. POST 405; anônimo 302; inexistente ou arquivado de terceiro 404. A US #32648 permanece sem Version; arquivo sob sprint-2 acompanha a feature, sem realocação da US.

## jornadas

As [quatro jornadas da sprint 2](sprint-2/jornadas-transversais.md) verificam a colaboração entre features. Cada caso declara todas as features/US verificadas e seus passos/oráculos; o campo singular feature_id é apenas o agrupamento principal, enquanto feature_ids representa a cobertura completa.

Criar dados próprios e contextos de navegador separados por ator. Autenticação feita por helper é preparação e não aprova automaticamente login. A jornada só conta como Passou se todos os resultados esperados forem observados. Se falhar antes do fim, registrar o passo da falha; passos posteriores não foram avaliados, portanto as features posteriores não podem ser marcadas como aprovadas.

Executar uma vez por caso/variação/camada; não multiplicar a execução pelo número de features. Os vínculos entre jornadas e features estão declarados em cada jornada. Essas jornadas complementam os cenários focados, que continuam responsáveis pelos negativos, limites e diagnóstico de cada regra.

## Dados de teste

Os valores abaixo definem as entradas das factories; não representam fixtures já implementadas. Cada teste cria apenas as contas, eventos, posts e inscrições citados no caso; restaurar o estado antes de cada variação.

### BASE

| Ator | Nome / username | E-mail | Documento | Perfil e situação |
| --- | --- | --- | --- | --- |
| ADMIN | Administradora / admin | admin@example.com | — | superuser/staff ativo, sem perfil |
| CLARA | Clara Almeida / clara | clara@example.com | CPF 52998224725 | voluntária ativa |
| JOAO | João Silva / joao | joao@example.com | CPF 11144477735 | voluntário ativo |
| CASA | Casa Amiga / casa | ong@example.com | CNPJ 11222333000181 | organização ativa, salvo variação que exige inativa |
| VIZINHA | ONG Vizinha / vizinha | vizinha@example.com | CNPJ 11444777000161 | organização ativa |
| NOVO | Novo Cadastro / novo | novo@example.com | CPF 93541134780 ou CNPJ 12345678000195 | ainda inexistente |

Senha comum de teste: `V0luntree!Teste2030`. Criar contas com `create_user`/`create_superuser`, nunca atribuir a senha diretamente ao campo. Guardar os objetos criados e usar seus PKs; não pressupor IDs 1, 2 etc. A massa não deve alcançar serviços reais.

Para a SPEC de filtros do admin, criar somente ADMIN, CLARA e CASA, deixando CASA inativa. O filtro de ativos deve retornar ADMIN e CLARA; comparar conjuntos, sem exigir ordenação não definida pela fonte.

### TIME

Fixar **T0 = 14/05/2030 às 09:00:00−03:00**, `America/Fortaleza`. `D` nas specs representa essa data, não a data real da máquina. Usar datetimes com timezone; `event_date` do formulário usa `%Y-%m-%dT%H:%M`, interpretado no fuso do projeto.

| Evento | Início | Duração | Vagas | Organizadoras |
| --- | --- | ---: | ---: | --- |
| Mutirão | T0 + 7 dias, 09:00 | 2h | 10 | CASA |
| Campanha | T0 + 8 dias, 09:00 | 4h | 10 | VIZINHA |
| Em andamento | T0 − 1h | 2h | 10 | CASA |
| Encerrado | T0 − 2 dias | 2h | 10 | CASA |

Descrição válida: `Limpeza da praça`. Local: `Praça Central`. Credenciamento desativado por padrão; ativar somente quando o cenário exige. `BASE` não cria inscrição ou presença automaticamente.

Nos casos de credenciamento, criar evento com início T0−1h e duração 2h. Para fronteiras, mover o relógio para início−1s, início, término−1s, término e término+1s. Não deslocar a data do evento para fabricar uma aprovação indevida. Presença é `showed_up_at = instante da confirmação`; `showed_up` é sua derivação booleana.

Congelar `django.utils.timezone.now` para regras, forms e `auto_now_add`. A tag `{% now %}` do Django instalado usa `datetime.now` dentro de `django.template.defaulttags`, portanto o relógio dessa renderização também precisa ser controlado por uma substituição de datetime que preserve o tipo. Isso é importante para revelar divergências entre lista e detalhes. Não basta congelar o relógio do navegador: ele não muda o relógio do servidor. Restaurar patches no teardown. No navegador, congelar a data de JavaScript quando datas relativas do feed fizerem parte da verificação; manter timers funcionando para leitura de câmera e carregamento.

### SORT e FILTER

SORT possui somente três eventos futuros, com atributos deliberadamente não correlacionados:

| ID lógico | Título | Data | Duração | Vagas |
| --- | --- | --- | ---: | ---: |
| E1 | Alfa | D+2 | 4h | 20 |
| E2 | Bravo | D+1 | 6h | 8 |
| E3 | Charlie | D+3 | 2h | 12 |

Título crescente: E1,E2,E3; data: E2,E1,E3; duração: E3,E1,E2; vagas: E2,E3,E1. Decrescente inverte a sequência. Empates não têm regra de desempate exportada: comparar grupos equivalentes ou usar valores distintos.

FILTER é outro conjunto, independente de SORT: E1 futuro D+7 com 2h; E2 futuro D+8 com 4h; E3 encerrado D−2 com 6h. Onde se exige conjunto com todos os estados, informar `open=` explicitamente na lista geral. Em Meus eventos, os eventos desse teste pertencem a CASA; adicionar um evento de VIZINHA como controle de isolamento quando indicado.

### PAGE e LAYOUT

PAGE: criar **53 eventos abertos**, títulos `Mutirão 001` a `Mutirão 053`, descrição com termo comum `paginacao`, duração 4h e vínculo com CASA. Aplicar `q=paginacao`, `duration_gte=2`, `order_by=title`, `order=-`. Resultado: 14 páginas; 4 registros por página, exceto a última com 1. A página 1 decrescente contém 053 a 050; a página 2, 049 a 046; a última, 001. Criar um evento de VIZINHA para confirmar que ele não entra em Meus eventos.

LAYOUT: título com 100 caracteres, local com 150 e 999999 vagas. Rodar em 320×568, 768×1024 e 1440×900, com escala 1 e CSS carregado. Comparar retângulos dos valores Local e Vagas; interseção positiva é falha. Truncamento é aceitável quando o valor completo permanece acessível por título/tooltip. Não usar screenshot vazio ou CSS ausente como aprovação.

### Posts, e-mail e câmera

- Posts P1/P2/P3: autores conhecidos e datas T0−2 dias, T0−1 dia e T0. Criar o modelo e depois ajustar `created_at` pela fixture quando precisar de datas distintas; `auto_now_add` sobrepõe a data em uma criação comum. Ordem esperada P3,P2,P1.
- Formular NOVO sem reaproveitar CPF/CNPJ/e-mail já criado, exceto nas variações explícitas de duplicidade. Em cada negativo, mudar somente um campo e verificar que User/perfil não foram criados parcialmente.
- E-mail: nesta baseline de Django 6.1, usar `MAILERS={"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}}` nos settings de teste e limpar outbox antes do teste. O projeto já configura MAILERS; sobrescrever apenas EMAIL_BACKEND não é o contrato correto dessa configuração. Uma ação de gerar produz uma mensagem para CLARA com anexo PNG; decodificar imagem e comparar o destino ao código exibido. GET/reload não envia.
- Código: URL absoluta do live server para `event:check_in` do evento e voluntário corretos. O host/porta são dinâmicos; não fixar localhost:8000 na massa.
- Câmera: simular permissão e frames contendo um QRCode válido com a URL dinâmica; executar o decoder verdadeiro. Testar negação de permissão, frames sem código e domínio externo separadamente. Encerrar tracks ao fechar o leitor. Artefatos de teste nunca confirmam presença apenas por abrir o QRCode: é preciso confirmar na página e verificar a inscrição.

### Seguir, curtir e jornadas

Seguir usa `Follow(follower=CLARA.user, followed=CASA.user)`. O botão fica em `user:profile`, acessível diretamente ou pelo link de autoria do feed. Testar a própria página para ausência da ação de auto-seguimento. O alvo das rotas é User.pk, não o PK do perfil de organização/voluntário.

Curtida usa `PostLike(post=post_de_CASA, user=CLARA.user)`. Nas variações com duas curtidas de terceiros, usar JOAO e CASA; Clara leva o total de 2 a 3 e novamente a 2, preservando terceiros. O HTTP envia formulário action=like/unlike; repetir a mesma action é idempotente. Comment usa post/author/parent/content/deleted_at. Os nomes foram conferidos no código integrado; não são novos CAs.

### SOCIAL-MERGE

- SOCIAL-PAGE: 22 posts ativos de CASA, títulos Post 01 a Post 22 e created_at T0−22min até T0−1min; 22 é o mais recente. Acrescentar post de JOAO e arquivado de CASA como controles. Atualizar created_at diretamente após criar para não depender da ordem/velocidade de auto_now_add.
- SOCIAL-COMMENTS: 22 comentários ativos do post, datas crescentes T0−22min a T0−1min, último respondendo ao primeiro. Um comentário excluído separado não entra no total ativo. Na variação de excluir o primeiro, total passa a 21; a última resposta continua na página 2, com pai apenas como contexto.
- SOCIAL-LIKES: 22 User distintos, usernames liker01 a liker22, e-mails liker01@example.com etc.; cada um com um PostLike do mesmo post. Datas crescentes; 22 é o mais recente. Outra curtida em outro post testa isolamento. Foto opcional; interceptar URLs de imagens no navegador para não depender de rede.
- Edição/arquivamento: guardar PK, author_id, created_at, conteúdo, comentários e curtidas antes da ação; controlar relógio posterior para updated_at/archived_at/deleted_at. Restaurar o estado antes de cada variação; não encadear fixtures entre testes.
- CNPJ: verificar registro legado sem máscara 11222333000181 contra entrada 11.222.333/0001-81 e registro mascarado contra entrada numérica. Em ambos, erro cnpj sem User/Organization parcial; cadastro novo válido persiste o formato normalizado do form.

Cada jornada cria sua própria massa. Contextos CASA/CLARA são independentes, mas usam o mesmo live server/banco de teste. Na jornada de presença, criar o evento para T0+1h e só avançar o relógio até esse instante após inscrição e geração do QRCode; isso respeita validação de criação futura e janela de credenciamento. Não reutilizar um evento criado por outro teste.

Factories e helpers serão implementados junto aos testes. A ausência atual desses arquivos significa trabalho de implementação previsto, não requisito de produto em aberto.

## Regras aprovadas

As regras abaixo complementam os IDs de US/CAs citados nos casos. São decisões de aceitação, sem criação de CAs no OpenProject. D22–D30 substituem o adiamento inicial dos itens sem descrição. As fontes de entrada foram retiradas desta entrega; os casos e seus identificadores permanecem documentados.

| ID | Assunto | Regra | Efeito nos testes |
| --- | --- | --- | --- |
| D01 | Testes funcionais | Cobrir HTTP e navegador real para interface, JavaScript e QRCode | Matriz distingue testes unitários, funcionais HTTP e de navegador |
| D02 | Divergência entre CA e código | Decidir cada divergência individualmente | Não substituir requisito pela implementação de forma automática |
| D03 | US de seguimento ausentes | #31117, #31119 e #31122 foram movidas para a próxima sprint | Fora do plano ativo 1/2; inclusão de conta seguida #31116 permanece na sprint 2 |
| D04 | Salvar e sair da criação | Ir para Meus eventos, conforme CA #32130 | O teste deve exigir esse destino e evidenciar o desvio atual |
| D05 | Confirmação de exclusão | Modal sobre a página atual, conforme CA #31198 | Cobrir abrir, cancelar e confirmar no navegador; a página atual de confirmação não atende ao requisito |
| D06 | QRCode e e-mail | Exibir o código e enviá-lo por e-mail | A falta de envio atual é uma divergência, não motivo para retirar o teste |
| D08 | Evento com inscrições | Bloquear exclusão, preservando evento e inscrições | Testar proteção também no servidor; checkbox não autoriza remoção |
| D09 | Protótipos ausentes | Adotar campos, ações e estrutura das telas atuais como referência aprovada | Testes estruturais e responsivos; não exigir anexos nem comparação pixel a pixel |
| D10 | Evento aberto | Até o término, calculado por início + duração | No término exato, considerar encerrado; unificar lista, detalhes e disponibilidade |
| D11 | Lista geral inicial | Somente eventos abertos; encerrados acessíveis por filtro | Listar todos exige escolha explícita de Todos; Meus eventos mantém todos os estados por padrão |
| D12 | Inscrição e cancelamento | Exigir confirmação antes de gravar | Cobrir cancelar a confirmação sem mutação e confirmar com persistência |
| D13 | Organização no formulário | Criadora entra automaticamente e não aparece na seleção; edição preserva vínculo atual e só altera outros vínculos explicitamente | Confirmação dos bugs/melhoria #33365/#33376, sem adicionar terceiros ao editar |
| D14 | Paginação | 4 por página; primeira/anterior/próxima/última, indicação atual e salto, preservando consulta | Critério mensurável para melhoria #33367; não adicionar escolha de tamanho |
| D15 | Janela de credenciamento | Somente entre início e término | Intervalo [início, término), no fuso America/Fortaleza; fora dele não registrar presença |
| D16 | Formato e momento do e-mail | Um PNG com o mesmo código por ação explícita Gerar/Gerar novamente; nada ao consultar/recarregar | Destinatário é o próprio voluntário; caixa de teste observa quantidade e conteúdo |
| D17 | Representação de presença | Aceitar showed_up calculado a partir de showed_up_at | False sem horário, True com horário; não criar outro booleano persistido |
| D20 | Auto-seguimento após merge | Manter o que diz o CA: impedir seguir a própria conta, sem vínculo | CA não determina HTTP 400; registrar o 302 com mensagem do binding atual sem enfraquecer a regra |
| D21 | Destino do cancelamento | Minhas inscrições | Exigir 302 para volunteer:mySubscriptions e lista atualizada |
| D22 | Reabertura de D07 | Reabrir os oito itens e aprovar as regras separadamente | D23–D30 registram as aprovações; existência de código não equivale a aprovação automática |
| D23 | Perfil próprio #31093 | Consulta autenticada de conta ativa com nome ou username, @username e tipo; sem edição/e-mail/documentos | Reabre a US na Sprint 1; consulta administrativa #31092 permanece distinta |
| D24 | Posts por usuário #31105 | Somente ativos da conta selecionada, mais recentes primeiro, 20/página, identificação e vazio; login e 404 para alvo inexistente/inativo | Reabre a US na Sprint 2; manter isolamento por autor |
| D25 | Editar post #31106 | Somente autor; modal JS e página alternativa; title 1–150/content 1–1000 após trim; preservar autor/criação; cancelar ou inválido não grava; terceiro 403 e arquivado sem edição | Reabre a US na Sprint 2 com contrato HTTP/JS explícito |
| D26 | Arquivar/restaurar #31107 | Autor confirma; arquivo privado reversível preserva conteúdo/curtidas/comentários e bloqueia mudanças enquanto arquivado | Reabre a US na Sprint 2; restauração devolve visibilidade e mantém relações |
| D27 | Listar comentários #31110 | Autor/texto/data cronológicos, 20 ativos/página, respostas aninhadas; ancestral fora da página só como contexto; excluído como marcador quando necessário | Reabre a US na Sprint 2; contexto não duplica contagem |
| D28 | Comentar/responder #31115 | Aprovar comentários iniciais e respostas aninhadas, autenticados, 1–1000 após trim; pai ativo do mesmo post; rejeição sem mutação/contador e sem comentários em arquivados | Reabre a US na Sprint 2; comentário raiz é suporte aprovado, não US inventada |
| D29 | Excluir comentário #31112 | Autor do comentário ou do post, com confirmação; remover texto e manter respostas; terceiro 403; contar só ativos e repetição sem novo decremento | Reabre a US na Sprint 2; exclusão lógica e cancelamento verificáveis |
| D30 | Consultar quem curtiu #32648 | Lista autenticada por post, nome/foto opcional/link de publicações, sem e-mail/documentos; mais recentes primeiro, 20/página e vazio; modal JS e página alternativa | Reabre a referência sem atribuir sprint à US; feature continua na Sprint 2 conforme fonte |
