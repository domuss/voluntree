# Voluntree

Os dados de demonstração são criados automaticamente pelas data migrations
`core.0002_example_data` e `core.0003_more_example_events`, sem depender do comando `popular_banco`.
O Dockerfile executa `python manage.py migrate --noinput` antes de iniciar
o Gunicorn; no Render, um deploy usando esse Dockerfile aplica a carga uma vez.
Os deploys seguintes preservam os dados e as alterações feitas nas contas.

A carga completa contém 20 voluntários, 6 organizações, 46 eventos, 497 inscrições,
20 interesses em eventos, 40 relações de seguidores, 6 publicações,
12 comentários (incluindo respostas) e 18 curtidas. Há eventos passados,
um evento no dia da aplicação com check-in habilitado e eventos futuros.
As datas são calculadas quando cada migration é aplicada, usando o dia local
da aplicação às 09h, no fuso configurado no Django (`America/Fortaleza`).
A carga inicial vai de 14 dias antes a 42 dias depois dessa data. A carga
complementar acrescenta 6 eventos por organização, de 45 a 190 dias depois,
com 20 vagas e 0, 5, 10, 15, 19 ou 20 inscritos (0%, 25%, 50%, 75%, 95% e 100%).
As 414 novas inscrições não têm credenciamento futuro registrado.

As datas ficam gravadas e não avançam a cada deploy. A migration complementar
preserva contas e eventos existentes e não repõe inscrições removidas quando
reexecutada. Se alguma conta de demonstração foi removida ou teve seus
identificadores alterados, utiliza apenas as contas ainda reconhecidas; os
totais acima pressupõem as 26 contas originais completas.

Contas disponíveis para login:

| Perfil | E-mail | Senha |
| --- | --- | --- |
| Voluntário | `demo_voluntario1@example.com` até `demo_voluntario20@example.com` | `Voluntree!Demo2026` |
| Organização | `demo_ong1@example.com` até `demo_ong6@example.com` | `Voluntree!Demo2026` |

As contas não têm acesso de administrador. Os títulos dos eventos e das
publicações têm o sufixo `(exemplo)` para identificar a demonstração.

As migrations usam modelos históricos e a conexão recebida pelo Django.
A reversão da carga complementar remove somente os novos eventos reconhecidos
e suas inscrições. A reversão da carga inicial remove as contas de exemplo
identificadas pelo par exato de usuário/e-mail, seus eventos reconhecidos e os
registros associados, removendo primeiro as inscrições que protegem eventos
e voluntários contra exclusão.

Para acrescentar os eventos sem limpar a carga atual:

```bash
python manage.py migrate core 0003_more_example_events
```

Para remover apenas os eventos complementares reconhecidos e recriá-los:

```bash
python manage.py migrate core 0002 --plan
python manage.py migrate core 0002
python manage.py migrate core
```

Para recriar toda a demonstração, substitua `0002` por `0001` nesses comandos.
A reversão até `0001` remove também as contas de demonstração e os dados
associados a elas, incluindo alterações feitas nessas contas. Use `--plan`
antes de reverter para conferir as migrations afetadas. A nova carga usa o dia
da reaplicação como referência; executar `migrate` sem reverter não repete a carga.

## Exportação de participantes (US 34670)

Organizações responsáveis podem usar **Exportar CSV** ou **Exportar Excel** em
**Acompanhamento de presença**. Os downloads contêm somente `Nome` e `Situação de credenciamento`,
com todas as inscrições atuais que correspondem ao filtro aplicado, na mesma
ordem da tela (nome e chave da inscrição como desempate), sem paginação.
Cancelamentos excluem a inscrição e, portanto, deixam de aparecer no arquivo.
Não existe situação separada de inscrição inativa no modelo atual.

O CSV usa UTF-8 com BOM, separador `;`, campos entre aspas e finais de registro
CRLF para compatibilidade com planilhas em português. O módulo `csv` do Python
escapa aspas, separadores e quebras de linha. Um resultado vazio ainda contém
o cabeçalho. O nome `participantes-<slug>-<id>-AAAA-MM-DD_HH-MM-SS.csv` identifica
o evento e o momento da geração no fuso configurado no Django.

A exportação CSV acrescenta um apóstrofo a textos iniciados por `=`, `+`, `-` ou
`@`, inclusive quando há espaços Unicode ou caracteres invisíveis antes do
prefixo. Textos com controles ou formatação Unicode no início também recebem
o apóstrofo. A detecção considera as categorias Unicode Cc e Cf; os caracteres
originais são preservados após o apóstrofo e o banco não é alterado. Todos os
valores textuais exportados passam por esse tratamento, além do escape CSV,
seguindo a estratégia de prefixação descrita na
[CWE-1236](https://cwe.mitre.org/data/definitions/1236.html).

O Excel (`.xlsx`) é gerado por XlsxWriter, com uma aba `Participantes` e as
mesmas duas colunas e regras de consulta do CSV. Seu nome segue o mesmo padrão,
com extensão `.xlsx`. Um resultado vazio gera uma planilha apenas com cabeçalho.
Os valores são gravados explicitamente com `write_string`, como células de
texto, sem conversão em fórmulas, números ou hyperlinks. Isso preserva acentos,
aspas, separadores, quebras de linha e os prefixos originais, sem acrescentar o
apóstrofo usado no CSV e sem alterar o banco. A implementação usa a
[escrita de texto do XlsxWriter](https://xlsxwriter.readthedocs.io/worksheet.html#worksheet-write-string).
Os testes leem o arquivo com openpyxl (dependência de desenvolvimento), com
detecção de fórmulas habilitada, e verificam os tipos das células.

Quando o evento não tem credenciamento habilitado, a tela de participantes
exibe um aviso, o total de inscritos e os dados de inscrição, com linhas neutras.
Indicadores, filtro, situações, horários e ações de credenciamento ficam ocultos.
Filtros de credenciamento antigos na URL são ignorados pela listagem e removidos
dos links de paginação e exportação. CSV e Excel continuam incluindo a coluna
de situação e os credenciamentos históricos; as exportações diretas mantêm seu
contrato de filtro e autorização. Com credenciamento habilitado, a tela mantém
o acompanhamento completo.

## Disponibilidade e cancelamento de eventos

`Event.is_active` indica que o evento ainda não começou, tem vagas e não está
cancelado. Detalhes, listagem e novas inscrições usam essa regra. O filtro de
eventos abertos usa o equivalente SQL `Event.objects.active()`, antes da
paginação. Eventos lotados continuam permitindo desistência e credenciamento
de participantes já inscritos, quando o credenciamento estiver habilitado.

Uma organização responsável pode acessar **Cancelar evento** nos detalhes ou
em **Meus eventos** e confirmar o cancelamento. A ação define `canceled=True`,
preserva inscrições, interesses e credenciamentos e bloqueia novas inscrições,
QR codes e credenciamentos. O acompanhamento e as exportações continuam
disponíveis para consulta do histórico. A migration `0014_event_canceled`
adiciona o campo com valor padrão falso; aplique-a com `python manage.py migrate`.

## Credenciamento nos detalhes e navegação

O bloco **Seu credenciamento** nos detalhes consulta somente a inscrição do
voluntário autenticado no evento aberto. Exibe **Credenciado** com data e hora,
ou **Não credenciado** enquanto `Subscription.showed_up_at` estiver vazio e
o evento tiver credenciamento habilitado. Sem credenciamento habilitado e
sem confirmação prévia, exibe **Credenciamento não habilitado**.
Sem inscrição, o bloco não aparece. O histórico continua visível em eventos
passados, cancelados ou com credenciamento desabilitado.

Os links **Voltar** preservam a origem interna, incluindo busca, filtros e
paginação. O navegador mantém a origem ao reabrir os mesmos detalhes após uma
ação, quando o armazenamento está disponível. Sem uma origem interna válida,
o link usa o destino padrão daquela tela. O retorno entre etapas do cadastro
continua separado da navegação entre páginas.
