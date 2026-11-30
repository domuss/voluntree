# Especificações de testes

Documentação final dos testes funcionais e unitários. Os casos mantêm IDs, objetivo, pré-condições, dados, passos e resultados esperados; as regras aprovadas e os contratos necessários estão incorporados às especificações.

| Área | Conteúdo |
| --- | --- |
| [Funcionais](funcionais/README.md) | Convenções, contratos HTTP, dados de teste e regras aprovadas |
| [Funcionais — Sprint 1](funcionais/sprint-1/README.md) | Cenários organizados por feature: 63 casos e 88 itens com variações |
| [Funcionais — Sprint 2](funcionais/sprint-2/README.md) | Cenários organizados por feature: 82 casos e 229 itens com variações |
| [Funcionais — Sprint 3](funcionais/sprint-3/README.md) | Especificações de Davi, Arthur, Mariana e Clara com vínculos aos pacotes do OpenProject |
| [Jornadas entre features](funcionais/sprint-2/jornadas-transversais.md) | Quatro jornadas de navegador, incluídas nos casos da Sprint 2 |
| [Consulta de curtidas — referência sem sprint](funcionais/sprint-2/feature-32647-consulta-de-curtidas-em-post.md) | 3 casos e 8 itens; a US #32648 continua sem sprint atribuída |
| [Unitários](unitarios/README.md) | 34 itens de componente e 4 de infraestrutura, com alvos e resultados esperados |
| [Unitários — Sprint 3](unitarios/sprint-3.md) | Pix e QR Code, gestão de eventos, login social, comentários e perfis |
| [Unitários existentes](unitarios/existentes.md) | Inventário dos 79 métodos atuais, limites e execução pelo Django |

O plano das Sprints 1 e 2 e a referência sem sprint somam 148 casos funcionais, com 325 itens ao contar variações, e 4 casos exclusivos de infraestrutura: **152 IDs de caso preservados**. Outros 14 casos têm cobertura complementar unitária e funcional; não somar suas aparições como requisitos distintos. Nesse plano há 303 itens funcionais HTTP e 219 de navegador; a camada é uma dimensão adicional de execução.

O [relatório da Sprint 3](../reports/sprint-3.md) reúne os resultados de Davi, Arthur, Mariana e Clara.

Um teste verifica um cenário, não necessariamente uma feature inteira. Uma feature exige vários cenários; uma jornada pode verificar várias features. Cada execução conta uma vez por caso, variação e camada. Todos os novos testes planejados permanecem Não executados até serem implementados e executados.

As US #31117/#31119/#31122 foram movidas da Sprint 2 e constam no plano da Sprint 3. A US #32648 permanece sem sprint. Os critérios #32185–#32187 da Sprint 3 estão na especificação de Clara. Os casos sem CA formal usam IDs locais vinculados às histórias ou às tarefas de origem.
