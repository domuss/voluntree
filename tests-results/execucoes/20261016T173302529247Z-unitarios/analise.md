# Análise da execução unitária inicial

[Relatório](relatorio.md) · [Resultados por método](resultados.csv) · [Log completo](execucao.log)

Foram executados os **53 métodos existentes**: **39 Passou, 8 Falhou e 6 Bloqueado**. O framework registrou 8 eventos de falha de asserção e 8 de erro; três falhas pertencem aos subtestes de um único método de navegação. A classificação por método evita contar esses eventos como três testes independentes.

| Módulo | Total | Passou | Falhou | Bloqueado |
| --- | ---: | ---: | ---: | ---: |
| core | 5 | 4 | 1 | 0 |
| organization | 28 | 16 | 6 | 6 |
| social | 8 | 8 | 0 | 0 |
| user | 11 | 11 | 0 | 0 |
| volunteer | 1 | 0 | 1 | 0 |

## Problemas observados

| Grupo local de análise | Resultado observado | Expectativa do teste/fonte | Tratamento recomendado |
| --- | --- | --- | --- |
| Navegação por perfil | Três subtestes da home recebem 302; o método espera conteúdo com 200 | Verificar links das páginas compartilhadas, CA #32207 | Revisar o fluxo atual da home e a forma de seguir o redirecionamento antes de avaliar os links |
| Relação antiga de participantes | Seis métodos de detalhes falham no setUp e um método de exclusão gera erro ao acessar `event.participants` | Preparar evento com participante antes de validar os objetivos dos casos | Atualizar a preparação dos testes para Subscription em tarefa posterior; os seis objetivos bloqueados não chegaram a ser avaliados |
| Campos do formulário | A lista real inclui `create_more` e `check_in_activated`, ausentes da expectativa | Lista exata anterior dos campos | Conciliar o teste com a evolução das US de criação e credenciamento; comparação estrutural não substitui o protótipo |
| Eventos ativos | Evento encerrado aparece na listagem geral | O teste e o CA #31563 esperam ausência de eventos encerrados | Confirmar a regra de ativo, confrontar implementação e CA e executar o caso funcional correspondente |
| Salvar e continuar criando | Ao enviar `continue_editing`, a aplicação redireciona para edição | O teste espera `/event/create/`; CA #32129 pede novo cadastro | O código usa `create_more` para criar outro evento; revisar o comando enviado pelo teste e validar o fluxo real |
| Salvar e sair da criação | O destino observado é a consulta do evento | O teste e o CA #32130 esperam Meus eventos | Validar o fluxo funcional e registrar divergência de produto se confirmada |
| Exclusão pelo organizador | A resposta redireciona à home, mas a checagem da página de destino encontra outro 302 | O teste espera home com resposta 200 após o redirecionamento | A asserção de redirecionamento interrompe o teste antes da verificação de remoção; revisar a expectativa de navegação, sem concluir que a exclusão falhou |
| Inscrição fora da descoberta padrão | `IntegrityError: NOT NULL constraint failed: organization_event.event_date` | Criar uma inscrição com evento e voluntário | A fixture de Event é incompleta; nomes de campos `Volunteer`/`Event` também divergem dos atuais, mas esse ponto ainda não é alcançado na execução |

O diagnóstico de preparação foi classificado como Bloqueado somente quando o erro impediu iniciar o método (`setUp`). A mesma referência antiga usada dentro do método de exclusão foi registrada como Falhou / Erro de execução. O log mantém a categoria original do Django para ambos.

Estes são **registros locais de análise**, sem tickets publicados, severidade acordada ou métricas consultadas no OpenProject. O tipo de exceção não determina a severidade de produto. Os testes existentes e a aplicação não foram alterados para esta documentação.

**Conclusão da suíte:** REPROVADA nesta baseline. **Avaliação da build:** NÃO AVALIADA, pois não houve execução funcional dos planos, confirmação de correções nem aplicação de um MTP do projeto. Os oito testes de social e os onze de user que passaram não demonstram cobertura integral das respectivas features.
