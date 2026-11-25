# Voluntree

Os dados de demonstração são criados automaticamente pela data migration
`core.0002_example_data`, sem depender do comando `popular_banco`.
O Dockerfile executa `python manage.py migrate --noinput` antes de iniciar
o Gunicorn; no Render, um deploy usando esse Dockerfile aplica a carga uma vez.
Os deploys seguintes preservam os dados e as alterações feitas nas contas.

A carga contém 20 voluntários, 6 organizações, 10 eventos, 83 inscrições,
20 interesses em eventos, 40 relações de seguidores, 6 publicações,
12 comentários (incluindo respostas) e 18 curtidas. Há eventos passados,
um evento no dia da aplicação com check-in habilitado e eventos futuros.
As datas são calculadas quando a migration é aplicada.

Contas disponíveis para login:

| Perfil | E-mail | Senha |
| --- | --- | --- |
| Voluntário | `demo_voluntario1@example.com` até `demo_voluntario20@example.com` | `Voluntree!Demo2026` |
| Organização | `demo_ong1@example.com` até `demo_ong6@example.com` | `Voluntree!Demo2026` |

As contas não têm acesso de administrador. Os títulos dos eventos e das
publicações têm o sufixo `(exemplo)` para identificar a demonstração.

A migration usa modelos históricos e a conexão recebida pelo Django.
Sua reversão remove as contas de exemplo identificadas pelo par exato de
usuário/e-mail, seus eventos e os registros associados, removendo primeiro
as inscrições que protegem eventos e voluntários contra exclusão.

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
