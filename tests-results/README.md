# Resultados de testes

Esta pasta padroniza os relatórios de execução. As especificações ficam em [tests-specs](../tests-specs/README.md); resultados e evidências de cada ciclo ficam em `execucoes/<ID>/`. Modelos não constituem evidência de execução.

Execução inicial disponível: [relatório dos 53 testes unitários](execucoes/20261016T173302529247Z-unitarios/relatorio.md), com **39 Passou, 8 Falhou e 6 Bloqueado**, e [análise dos problemas](execucoes/20261016T173302529247Z-unitarios/analise.md). A suíte foi reprovada; os casos funcionais das sprints permanecem Não executados.

## Testes unitários

Com as dependências do projeto já instaladas, executar a partir da raiz:

```bash
.venv/bin/python tests-results/executar_unitarios.py
```

O script usa o runner do Django, banco de teste em memória e os testes existentes. Acrescenta explicitamente `apps.volunteer.tests.unit.subscriptionTestCase`, que a descoberta padrão não encontra. Gera uma pasta com ID `<data-hora-UTC>-unitarios` e quatro arquivos:

| Arquivo | Conteúdo |
| --- | --- |
| `relatorio.md` | Escopo, baseline, ambiente, métricas, problemas, situação da suíte e limite da avaliação da build |
| `resultados.csv` | Uma linha por método, com US/CAs relacionados, status, duração e diagnóstico |
| `resultados.json` | Metadados, comando, código de saída, alterações locais e resultados estruturados |
| `execucao.log` | Saída completa, falhas de asserção, subtestes e rastreamentos dos erros |

Para reproduzir apenas a descoberta padrão de 52 métodos:

```bash
.venv/bin/python tests-results/executar_unitarios.py --somente-descobertos
```

Os comandos originais continuam disponíveis:

```bash
.venv/bin/python manage.py test --noinput --verbosity 2
.venv/bin/python manage.py test apps.volunteer.tests.unit.subscriptionTestCase --noinput --verbosity 2
```

O script não corrige testes nem a aplicação. Retorna código 0 quando o runner conclui sem falhas/erros, 1 quando os testes apresentam falhas/erros, e 2 se a execução é interrompida por erro de infraestrutura após sua inicialização. A situação da suíte exige ainda que todos os métodos registrados tenham passado; um teste ignorado ou bloqueado impede a classificação APROVADA mesmo se o framework retornar 0. Falha de importação/inicialização anterior à abertura do log deve ser registrada manualmente pelo modelo.

## Aceitação funcional por sprint

1. Criar `execucoes/<data-hora-UTC>-sprint-1-funcionais/` ou equivalente para sprint 2.
2. Copiar [relatorio.md](templates/relatorio.md) e filtrar [casos-funcionais.csv](templates/casos-funcionais.csv) pela sprint. O CSV já contém os 165 itens do plano completo, todos inicialmente Não executados.
3. Preencher baseline, ambiente, executor, dados, resultado observado, status e evidência para cada caso/variação. Salvar prints, vídeos ou logs em `evidencias/` e referenciá-los por caminho relativo.
4. Para cada divergência, usar [defeito.md](templates/defeito.md), distinguir problema do teste/ambiente de problema do produto e preencher link real do OpenProject quando houver publicação.
5. Consolidar por sprint e feature, registrar confirmação de correções e limitações, e emitir a avaliação da build segundo o MTP definido para o projeto.

Uma reexecução cria outro ciclo e referencia a execução/defeito anterior; preservar os resultados anteriores. Não trocar o resultado de uma execução histórica pelo resultado da reexecução.

## Estados e contabilização

| Estado | Uso |
| --- | --- |
| Passou | Todos os resultados esperados do item foram observados |
| Falhou | Houve divergência entre resultado observado e esperado; registrar reprodução e evidência |
| Bloqueado | Ambiente, dados, preparação ou dependência impediram a validação; registrar motivo |
| Não executado | O item do plano ainda não foi tentado |

Na suíte unitária, falha de asserção ou exceção durante o método vira Falhou; exceção em `setUp`, `setUpClass` ou `setUpModule` vira Bloqueado por preparação. A categoria técnica permanece no CSV e o evento original fica no log. Essa classificação não decide se existe defeito do produto. Testes ignorados pelo framework são Bloqueados, com motivo. O adaptador foi direcionado à suíte existente; ao adicionar mecanismos como expectedFailure ou paralelismo, revisar o registro antes de adotá-los.

**Unidade funcional:** caso concreto ou variação de SPEC. **Unidade unitária:** método de teste. `subTest` não aumenta o número de métodos; seus problemas ficam associados ao método pai. Não somar resultados funcionais e unitários em uma única taxa de aprovação.

- Planejados = Passou + Falhou + Bloqueado + Não executado.
- Executados com validação = Passou + Falhou.
- Tentados = Passou + Falhou + Bloqueado.
- Aprovação dos executados = Passou / (Passou + Falhou) × 100.
- Cobertura de execução = (Passou + Falhou) / Planejados × 100.
- Aprovação do plano = Passou / Planejados × 100. Esta é a taxa apresentada pelo script unitário.
- Denominador zero: informar N/A, sem concluir aprovação.

O `unittest` conta eventos de falha/erro: vários subtestes podem falhar no mesmo método. O relatório apresenta eventos técnicos separadamente dos totais por método. Em falha global de ambiente, informar o impedimento e manter os casos ainda não iniciados como Não executados no plano, sem presumir que passaram.

## Defeitos e avaliação

O [PDF de referência](../tests-specs/model/AULA%20-%20FLUXO%20TESTES%20FUNCIONAIS.pdf) descreve severidades: **Baixo**, impacto mínimo sem bloqueio; **Médio**, impacto pontual com contorno; **Alto**, compromete funcionalidade importante; **Crítico**, bloqueia o uso do sistema. Como não há MTP do projeto, usar essas descrições como referência inicial e registrar a classificação acordada, sem atribuir severidade apenas pelo tipo de exceção.

Para a **suíte unitária**, a convenção local é APROVADA somente com todos os métodos registrados em Passou, sem erro de infraestrutura. Caso contrário, REPROVADA. Essa convenção serve ao relatório de automação; o código de saída nativo é preservado separadamente.

Para a **build**, o PDF prevê APROVADA, PARCIALMENTE APROVADA ou REPROVADA conforme o MTP. Até definir limiares, defeitos impeditivos e executar o escopo funcional, usar **NÃO AVALIADA**, explicando o que falta. Aprovação unitária não aprova a sprint.

Não há consulta nem publicação automática de bugs/melhorias no OpenProject. Quantidades abertas/fechadas devem ser N/D até obter evidência; ausência de consulta não significa zero. O relatório deve separar bugs novos, correções confirmadas, regressões e melhorias.
