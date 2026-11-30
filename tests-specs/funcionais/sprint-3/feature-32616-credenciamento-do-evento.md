# Sprint 3 — Feature #32616: Credenciamento do evento

[Plano da sprint](README.md) · [Convenções e dados](../README.md) · [Resultado da execução](../../../reports/sprint-3.md#arthur-araújo)

**Classificação:** especificação funcional de aceitação. **Responsável:** Arthur Araújo. **Fonte:** export do OpenProject de 30/11/2026, pp. 4–5, 8–11 e 14.

Esta confirmação dá continuidade ao [caso do bug #33378 na Sprint 2](../sprint-2/feature-32616-credenciamento-do-evento.md#spec-s2-bug33378-presenca-nos-detalhes--mostrar-presença-ao-próprio-voluntário).

A atribuição de Arthur consta nas tarefas do pacote.

## Bug #33378 — Usuário não consegue ver que foi credenciado em detalhes dos eventos

**Estado no OpenProject:** `Closed`. **Tarefas:** #34948, #34949, #34952.

### SPEC-S3-BUG33378-presenca-nos-detalhes — Mostrar o credenciamento do titular nos detalhes do evento

**Objetivo:** Mostrar o credenciamento do titular nos detalhes do evento.

**Origem:** Bug #33378. **Classificação:** funcional de aceitação / confirmação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:event_details` (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Autenticar o voluntário da variação, abrir os detalhes e conferir a situação do credenciamento. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Inscrito credenciado | Mostrar o estado e o horário do credenciamento próprio. |
| V02 | Inscrito pendente | Mostrar a situação pendente apenas para sua inscrição. |
| V03 | Sem inscrição ou com presença de outra conta/evento | Omitir dados alheios do credenciamento. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

## US #34668 — Acompanhamento de presença por evento

**Estado no OpenProject:** `Closed`; CAs #34673–#34675 em `New`. **Tarefas:** #34676, #34677, #34679, #34680; #38021–#38023 sem atribuição.

### TC-S3-US34668-CA34673 — Consultar lista de presença e atualizar totais

**Objetivo:** Consultar lista de presença e atualizar totais.

**Origem:** CA #34673. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:event_attendance` (GET), `event:checked_in` (GET) e `event:check_in` (GET/POST).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o acompanhamento de A; credenciar um inscrito e voltar à listagem. | Somente participantes de A são exibidos. Inscritos, credenciados e não credenciados têm totais coerentes com os registros. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34668-CA34674 — Filtrar credenciamento e preservar a paginação

**Objetivo:** Filtrar credenciamento e preservar a paginação.

**Origem:** CA #34674. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:event_attendance` (GET), `event:checked_in` (GET) e `event:check_in` (GET/POST).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o acompanhamento, aplicar o filtro e seguir os links de página quando houver mais de uma página. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Filtros de credenciados e pendentes com mais de uma página | Aplicar o filtro antes de paginar e preservar sua seleção. |
| V02 | Evento vazio e filtro sem resultado | Distinguir os dois estados e manter a consulta utilizável. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34668-CA34675 — Restringir o acompanhamento às organizações responsáveis

**Objetivo:** Restringir o acompanhamento às organizações responsáveis.

**Origem:** CA #34675. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:event_attendance` (GET), `event:checked_in` (GET) e `event:check_in` (GET/POST).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Com o perfil da variação, abrir a URL direta de acompanhamento do evento. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Responsável ou coorganizadora | Permitir o acesso à presença do próprio evento. |
| V02 | Outra ONG, voluntário ou visitante por URL direta | Recusar acesso à lista alheia e exigir sessão para visitante. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34668-checkin-unificado — Usar a tela unificada de acompanhamento e credenciamento

**Objetivo:** Usar a tela unificada de acompanhamento e credenciamento.

**Origem:** US #34668 e tarefas #38021–#38023. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:event_attendance` (GET), `event:checked_in` (GET) e `event:check_in` (GET/POST).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Abrir o caminho de navegação da variação ou confirmar a presença e reconsultar a tela unificada. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Abrir pelos detalhes, Meus eventos ou rota anterior | Conduzir à tela unificada e manter filtros e permissões. |
| V02 | Confirmar presença e reabrir o registro | Atualizar situação e indicadores, com o participante contado uma vez. |
| V03 | Leitura pela câmera na tela unificada | Abrir o fluxo de credenciamento do participante lido. |

**Automação:** Funcional HTTP, Funcional navegador. **Prontidão:** Pronto para execução.

## US #34670 — Exportação da lista de participantes do evento

**Estado no OpenProject:** `Closed`; CAs #34692–#34694 em `New`. **Tarefas:** #34695, #34697–#34699.

### SPEC-S3-US34670-CA34692 — Exportar o CSV completo além da página atual

**Objetivo:** Exportar o CSV completo além da página atual.

**Origem:** CA #34692. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:export_participants` (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Baixar o CSV, ler o cabeçalho e comparar suas linhas com os inscritos e situações do evento. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Evento com participantes em duas ou mais páginas | Exportar todo o evento, sem limitar à página atual. |
| V02 | Evento com inscritos credenciados e pendentes e participantes de outro evento | Exportar cabeçalho, nome e situação somente do evento solicitado. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34670-CA34693 — Preservar filtro, ordem e caracteres na exportação

**Objetivo:** Preservar filtro, ordem e caracteres na exportação.

**Origem:** CA #34693. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:export_participants` (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Baixar e ler o CSV preparado pela variação. Comparar cabeçalho, ordem e valores com a consulta esperada. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Filtro ativo com resultado | Preservar filtro e ordem no CSV. |
| V02 | Nomes com acentos, delimitadores, aspas ou quebras | Preservar o conteúdo nas células do CSV. |
| V03 | Resultado vazio, com ou sem filtro | Gerar apenas o cabeçalho. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.

### SPEC-S3-US34670-CA34694 — Restringir o CSV às organizações responsáveis

**Objetivo:** Restringir o CSV às organizações responsáveis.

**Origem:** CA #34694. **Classificação:** especificação funcional de aceitação. **Execução:** [resultado e evidência](../../../reports/sprint-3.md#arthur-araújo).

**Contrato HTTP:** `event:export_participants` (GET).

**Pré-condições e dados:** Casa Amiga responsável, uma coorganizadora autorizada, outra ONG sem vínculo, dois eventos e inscrições em ambos. Usar participantes credenciados e pendentes, evento vazio, títulos/descrições acentuados e participantes suficientes para duas páginas.

| # | Passo | Resultado esperado |
| --- | --- | --- |
| 1 | Com a sessão da variação, solicitar diretamente o download do evento e conferir a resposta. | Verificar o resultado da variação. |

Restaurar o estado inicial antes de cada variação.

| Variação | Entrada/estado | Resultado esperado |
| --- | --- | --- |
| V01 | Outra ONG ou troca de evento por URL direta | Recusar sem retornar o arquivo do evento alheio. |
| V02 | Visitante ou conta sem organização | Impedir download sem o perfil autorizado. |

**Automação:** Funcional HTTP. **Prontidão:** Pronto para execução.
