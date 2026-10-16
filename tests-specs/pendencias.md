# Pendências e limites das fontes

A alocação considera os arquivos atualizados com `Version`. As pendências abaixo não foram resolvidas por suposição de regras de negócio.

| Item | Evidência | Tratamento |
| --- | --- | --- |
| CA #32129 | Version Sprint 2; relacionado às US #32113 (Sprint 1) e #32210 (Sprint 2) | Referenciado na sprint 1 e especificado/contabilizado apenas na sprint 2 |
| CAs #32185, #32186 e #32187 | Version Sprint 3 no XLS de relações; relacionados à alteração do perfil | Fora da aceitação das sprints 1 e 2; testes unitários atuais podem exercitá-los |
| CA #31212 | Sem Version; relacionado explicitamente à US #31146 da Sprint 1 | Incluído no plano da US com ressalva de origem; não se atribuiu sprint ao item-fonte |
| Agrupadores de CAs | #31196, #31200, #32127, #32145, #32201, #32213, #32214, #32215, #32226 e #32617 sem Version | Preservados no índice; cobertura pelos critérios específicos relacionados às US |
| CA #32203 | Agrupador da proteção por perfil, com filhos #32204, #32205 e #32207 | Sem caso adicional que duplique os filhos |
| US #32648 / feature #32647 | US somente referenciada nas relações, sem Version, descrição ou CAs; feature em Sprint 2 | Registrar consulta de curtidas como definição pendente da feature, sem atribuir a US a uma sprint nem criar caso executável |
| Tarefa #32485 | Vinculada ao épico #30415, sem vínculo direto a US/feature | Preservada no índice; não estabelecer cobertura de US por inferência |
| Tarefa #32610 | Vinculada diretamente à feature #30982 | Documentada na feature de inclusão de conta seguida |
| Protótipos dos CAs #31201 e #32128 | Descrições apontam para os anexos 2038 e 2079, cujos arquivos não foram fornecidos | Comparação visual Bloqueada quando executada sem os anexos; presença de campos não comprova conformidade visual |
| Estado “ativo” dos eventos | Fontes exigem eventos ativos, sem definir precisamente fronteira de data/duração | Testar estados claramente futuros/encerrados; confirmar regra antes dos testes de fronteira |
| Filtros | CAs listam data, duração e aberto, sem detalhar todos os operadores/combinações | Matrizes de dados propostas explicitamente; completar conforme regra aprovada |
| Exclusão de evento com inscritos | Tarefa exige aviso/checkbox; fonte não define remoção ou preservação das inscrições | Caso de aviso cancela a ação; definir política de persistência antes de aprovar exclusão com inscritos |
| MTP e aprovação de build | PDF menciona MTP, mas nenhum foi fornecido | Reportar a suíte separadamente e manter aprovação da build Não avaliada até definir critérios e executar aceitação |
| Bugs e melhorias anteriores | Não há export de defeitos ou lista de correções a confirmar | Campo de revalidação pendente no ciclo; não inventar IDs nem métricas do OpenProject |

## US com definição insuficiente para caso executável

| Sprint | Feature | US | Informação ausente |
| --- | --- | --- | --- |
| 1 | #30909 | #31093 — Consulta de perfil próprio | Descrição e CAs; tarefa #32171 apenas configura UserAdmin e não define o comportamento do perfil próprio |
| 1 | #31145 | #31147 — Criação de repositório no Github | URL/alvo verificável, descrição, tarefas e CAs |
| 2 | #30971 | #31105 — Listagem de post do Usuário | Descrição, tarefas e CAs |
| 2 | #30954 | #31106 — Alteração de post | Descrição, tarefas e CAs |
| 2 | #30962 | #31107 — Arquivação de Post | Descrição, tarefas e CAs |
| 2 | #30978 | #31110 — Listagem básica de Comentários | Descrição, tarefas e CAs |
| 2 | #30976 | #31112 — Exclusão de Comentário | Descrição, tarefas e CAs |
| 2 | #30981 | #31115 — Cadastro de Comentário em Comentário | Descrição, tarefas e CAs |

Essas oito US integram o escopo documental de suas sprints, mas não têm passos e oráculo de teste suficientes. Não são contadas como casos aprovados, reprovados ou executados. A pendência de definição deve constar nas limitações do relatório.

US sem CA formal, mas com descrição ou tarefas suficientes, possuem casos derivados identificados: inscrição, cancelamento e listagem de inscrições, login, cadastros, deixar de seguir e listas de contas. A origem está em cada caso; esses cenários precisam de confirmação funcional para servir como aceite formal.

## Divergências entre fonte, implementação e automação

O inventário unitário registra testes desatualizados, cobertura parcial e critérios da sprint 3. A implementação atual também pode divergir de expectativas explícitas, como redirecionamento após criar evento, modal de exclusão e envio de QRCode por e-mail. Inspeção de código indica pontos a verificar; não substitui execução do caso funcional nem classifica automaticamente um defeito de produto. Registrar o observado, confrontar com o CA e distinguir defeito do teste de defeito funcional.
