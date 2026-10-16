# Especificações de testes — Voluntree

As sprints foram organizadas pelo campo **Version dos arquivos atualizados**, sem divisão inferida. Cada sprint possui um plano e um arquivo por feature, preservando os IDs de features, US, tarefas e critérios de aceitação do OpenProject.

| Plano | US | Features na sprint | Casos TC/SPEC | Execuções com variações |
| --- | ---: | ---: | ---: | ---: |
| [Sprint 1](sprint-1/README.md) | 22 | 19 | 62 | 74 |
| [Sprint 2](sprint-2/README.md) | 25 | 24 + 1 pendente | 43 | 91 |
| Total | 47 | 40 distintas | 105 | 165 |

As features podem continuar na sprint seguinte. Há 39 features com US alocadas e a feature #32647 da sprint 2 cuja US está sem sprint. Os casos contemplam os 90 critérios específicos das sprints 1 e 2 e o CA #31212 sem sprint, explicitamente relacionado à US #31146 da sprint 1. O CA #32203 é um agrupador, detalhado pelos CAs #32204, #32205 e #32207. Outros 14 casos derivam de descrições de US ou tarefas e estão identificados dessa forma; nenhum novo CA foi criado. Oito US permanecem sem caso executável por insuficiência de requisitos, conforme [pendências](pendencias.md).

## Fontes e rastreabilidade

| Fonte | Uso |
| --- | --- |
| [CSV de pacotes](fonts/OpenProject_Work_packages_2026-10-1620261016-772-845bew.csv) | Título, descrição, status e Version de 269 itens |
| [XLS de pacotes](fonts/OpenProject_Work_packages_2026-10-1620261016-772-a9b8dw.xls) | Mesmos itens, com quebras de linha e descrições completas |
| [XLS com relações](fonts/OpenProject_Work_packages_2026-10-1620261016-772-i8pmi.xls) | Relações child of, parent of, Related To e Part of; inclui referências ausentes da lista principal |
| [Modelo de testes](model/AULA%20-%20FLUXO%20TESTES%20FUNCIONAIS.pdf) | QR, análise dos CAs, TC/SPEC, anatomia dos casos, execução, defeitos e relatório |
| Código e testes de `apps/` | Inventário de automação existente e suas limitações |

[fontes-rastreabilidade.csv](fontes-rastreabilidade.csv) consolida os 325 itens identificados na lista e nas relações, mantendo a sprint original, pai, relações e descrição disponível. A lista contém 130 tarefas, incluindo subtarefas; todas constam no índice, inclusive a tarefa #32485 associada diretamente a um épico. Os arquivos fornecidos foram preservados; seus hashes estão em [fontes.sha256](fontes.sha256), verificáveis com `sha256sum -c tests-specs/fontes.sha256` a partir da raiz.

[casos.csv](casos.csv) contém uma linha por caso/variação, com sprint, feature, US, CA, origem e caminho da especificação. [unitarios.csv](unitarios.csv) relaciona os 53 métodos existentes às fontes. Vínculo indica cobertura relacionada, que pode ser parcial; não equivale à aprovação de um critério.

## Aplicação do modelo do PDF

1. **QR:** os planos QR-S1 e QR-S2 delimitam as US por sprint. Informar a build/commit, ambiente, responsável e bugs/melhorias a revalidar antes de executar.
2. **Análise e modelagem:** os CAs originais são transcritos nas features. `TC` representa um cenário concreto; `SPEC` reutiliza os mesmos passos com entradas e resultados parametrizados. A hierarquia em Markdown e os índices CSV representam a modelagem neste repositório; não foram criados projetos no XMind/TestLink.
3. **Especificação:** cada caso contém ID, título, objetivo, origem, pré-condições/dados e passos com resultado esperado por ação. Casos derivados apenas de US/tarefas são sinalizados e não substituem definição de CAs.
4. **Execução:** executar cada variação separadamente e registrar Passou, Falhou, Bloqueado ou Não executado, com resultado observado e evidência. Os casos funcionais desta documentação começam como **Não executado**.
5. **Defeitos:** documentar reprodução, resultado atual/esperado, plataforma, versão, módulo, autor, evidência e severidade usando o [modelo de defeito](../tests-results/templates/defeito.md). Publicação no OpenProject exige um registro real; a documentação não cria tickets.
6. **Relatório:** usar os [modelos e convenções de tests-results](../tests-results/README.md), separando aceitação funcional, confirmação de correções e testes unitários. O PDF condiciona aprovação da build ao MTP; não há MTP de projeto nas fontes.

## Identificação e dados comuns

- `TC-S1-US31124-CA31604`: caso concreto da sprint 1, US #31124, CA #31604.
- `SPEC-S2-US31126-CA32221/V01`: primeira variação de uma especificação parametrizada. O ID completo com variação é a unidade de contabilização funcional.
- Casos sem CA usam uma chave descritiva, por exemplo `TC-S1-US31127-inscricao`, e indicam sua origem na US/tarefa.
- `D` é o dia da execução, no fuso `America/Fortaleza`. Datas futuras e passadas devem ser recalculadas em cada ciclo; usar os horários indicados nos casos.
- Usar ambiente isolado e contas fictícias: administradora, voluntária Clara, voluntário João, organizações Casa Amiga e ONG Vizinha. Cada cenário informa seus vínculos; não presumir que o cadastro feito por outro teste está disponível.
- Dados completos para um evento válido: título único, descrição, local, data/hora futura, vagas e duração em horas; organizadoras conforme o caso. Restaurar o estado inicial entre casos e variações.
- Os CPFs/CNPJs de exemplo são dados de validação em ambiente de teste. Usar senhas de teste que atendam ao formulário. E-mail e câmera exigem ambiente observável quando fizerem parte do resultado esperado.

## Testes unitários existentes

O [inventário dos testes unitários](testes-unitarios.md) documenta os 53 métodos, seus objetivos, fontes e limites. Vários usam o cliente Django e persistência; eles não executam um navegador. As pastas de testes funcionais e de integração não possuem testes implementados.

As execuções ficam exclusivamente em [tests-results](../tests-results/README.md). A suíte atual é regressão da baseline atual; não representa execução histórica de cada sprint. `Closed`, prioridade de tarefa, presença de código e existência de teste não constituem evidência de aprovação.
