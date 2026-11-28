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

## Autenticação local e Google (django-allauth)

### Arquivos estáticos no deploy

O Dockerfile executa `collectstatic` durante o build. Isso reúne os arquivos dos
apps em `staticfiles/`; o WhiteNoise, logo após `SecurityMiddleware`, entrega
esses arquivos em `/static/` pelo mesmo processo do Gunicorn, inclusive com
`DEBUG=False` e sem exigir login. O backend de armazenamento comprime CSS e
JavaScript quando isso reduz o tamanho. Não é necessário um Nginx separado
para esse deploy.

Fora do Docker, instale as dependências e colete os arquivos antes de iniciar
ou reiniciar o Gunicorn:

```bash
uv sync --locked
uv run python manage.py collectstatic --noinput
```

Depois de publicar a imagem atualizada, confira os caminhos
`/static/user/auth.css`, `/static/user/google-g.png` e
`/static/user/signup-profile.js`. Eles devem retornar HTTP 200 com tipos CSS,
PNG e JavaScript, respectivamente, mesmo sem uma sessão autenticada.
`staticfiles/` é um artefato de build e está excluído do Git e do contexto do
Docker; os arquivos originais em `apps/*/static/` continuam versionados.

O teste `apps.core.tests.functional.test_staticfiles` coleta os arquivos numa
pasta temporária e verifica entrega, compressão, cache, arquivos inexistentes
e preservação da proteção das rotas privadas com `DEBUG=False`, sem banco.

### Integração de contas

Login, logout e cadastro usam os fluxos do django-allauth, com um único backend:
`allauth.account.auth_backends.AuthenticationBackend`. Contas existentes mantêm
senhas, perfis e permissões. O acesso com senha usa **e-mail**; o nome de usuário
continua identificando o perfil. As URLs `/user/login/`, `/user/logout/` e os
cadastros de voluntário e organização continuam disponíveis. Sessões gravadas
com o backend antigo exigirão novo login após a implantação.

Instale as dependências e aplique as migrations do allauth antes de iniciar:

```bash
uv sync --locked
uv run python manage.py migrate
```

Não há migrations novas dos modelos de domínio. Não é necessário instalar
`django.contrib.sites` nem cadastrar um `SocialApp` no admin.

### Habilitar Google

1. No Google Cloud, crie/configure o aplicativo OAuth e a tela de consentimento.
   Crie um cliente OAuth do tipo **Aplicativo da Web**.
2. Cadastre a URI de retorno exata de cada ambiente:
   - Desenvolvimento: `http://127.0.0.1:8000/accounts/google/login/callback/`.
   - Produção: `https://SEU-DOMINIO/accounts/google/login/callback/`.
   Se usar `localhost`, cadastre também esse endereço explicitamente. Confira
   `ALLOWED_HOSTS`, HTTPS e os cookies seguros do ambiente. Em desenvolvimento
   com HTTP, use `DEBUG=True`. Se houver proxy, a aplicação deve reconhecer o
   esquema HTTPS encaminhado por um proxy confiável.
3. Em modo de teste no Google, inclua os usuários autorizados na tela de
   consentimento; publique o aplicativo quando estiver pronto para uso externo.
4. Configure as variáveis no ambiente, sem versionar suas credenciais:

   ```dotenv
   GOOGLE_LOGIN_ENABLED=True
   GOOGLE_CLIENT_ID=seu-client-id.apps.googleusercontent.com
   GOOGLE_CLIENT_SECRET=seu-client-secret
   ```

Sem habilitação, o botão não aparece e as URLs diretas do Google retornam 404.
Habilitação com credenciais incompletas impede a inicialização com mensagem
clara. Não cadastre o mesmo cliente também em `SocialApp`: as duas fontes podem
causar ambiguidade. A configuração do projeto usa `SOCIALACCOUNT_PROVIDERS` e
variáveis de ambiente, conforme a
[documentação de configuração de provedores](https://docs.allauth.org/en/latest/socialaccount/provider_configuration.html).

### Cadastro, vinculação e validação manual

- Na tela de login ou de cadastro, clique em **Continuar com Google**. A ação
  usa POST com CSRF e o fluxo de redirecionamento OAuth com PKCE; não usa One Tap.
- No primeiro acesso, revise o nome, escolha o perfil e preencha nome de usuário
  e CPF ou CNPJ. A conta e seu perfil só são gravados após a validação completa,
  em uma transação. Contas sociais são criadas sem senha utilizável.
  Ao escolher o perfil, a tela mostra somente CPF para voluntário ou CNPJ para
  organização; o documento oculto fica desabilitado e não é enviado. Sem
  JavaScript, os dois campos continuam disponíveis e a validação é feita no servidor.
- O e-mail recebido do provedor fica somente para leitura no cadastro. Se o
  provedor não retornar e-mail, o formulário exige um. O estado de verificação
  retornado pelo provedor é preservado, sem marcar todos os e-mails como
  verificados e sem alterar a política local de verificação.
- Um e-mail já cadastrado não provoca associação automática. Entre na conta
  existente e abra **Contas conectadas** no menu de perfil ou no próprio perfil.
  Clique em **Conectar Google** e confirme a autenticação quando solicitada.
  A página oferece somente provedores ainda não vinculados à conta; depois de
  desconectar, a opção volta a aparecer. O botão de login permanece disponível.
- Conectar um provedor não altera nome, e-mail ou tipo de perfil da conta
  existente. Uma identidade já vinculada a outro usuário não pode ser tomada.
- Para remover um vínculo, use **Desconectar**. O último acesso não pode ser
  removido se a conta não tiver senha. A reautenticação padrão dura cinco
  minutos: contas com senha podem confirmá-la; contas sem senha usam código
  para um e-mail verificado. É possível definir uma senha pelo fluxo padrão do
  allauth em `/accounts/password/set/`.
- Configure entrega de e-mail em produção para que os códigos de reautenticação
  funcionem. `MAILERS` aceita JSON com a configuração do Django (exemplo em
  `.env.example`) e `DEFAULT_FROM_EMAIL` define o remetente. O padrão imprime
  mensagens no console, adequado para desenvolvimento. Nunca exponha códigos
  ou logs de e-mail publicamente.
  Consulte o [guia de e-mail, confirmação e recuperação](docs/email-confirmacao-recuperacao.md)
  para entender a diferença em relação ao OAuth, configurar SMTP e validar a entrega.
- O admin exige login pelo allauth, via `secure_admin_login`, e mantém a
  restrição a usuários ativos com `is_staff`. As demais permissões do Django
  continuam sendo aplicadas.

Para validar, crie uma conta de cada perfil, saia e entre novamente pelo
Google, conecte um Google a uma conta local e confira os conflitos e a remoção
do último vínculo. Verifique também cancelamento no Google, login com senha,
retorno à página solicitada e bloqueio de usuários desativados. Não são
armazenados tokens de acesso/atualização. Os campos legados `google_id` e
`facebook_id` permanecem preservados e não são usados para autenticação.

### Botões de autenticação

O botão Google usa um componente próprio com fundo branco, borda e ícone
colorido, seguindo a [referência visual do Google](https://developers.google.com/identity/branding-guidelines).
O [logotipo oficial](https://developers.google.com/static/identity/images/g-logo.png)
é servido localmente em `apps/user/static/user/google-g.png`.

### Adicionar outro provedor

Adicione o app de provedor oficial em `INSTALLED_APPS`, suas configurações em
`SOCIALACCOUNT_PROVIDERS`, credenciais por ambiente e a URI de retorno exigida
pelo provedor. Os botões usam o registro de provedores do allauth, e o formulário
complementar e as regras de perfil são compartilhados. Não é necessário criar
outro backend ou copiar o fluxo de cadastro. Revise os escopos e o tratamento
de e-mail verificado específico do novo provedor. Provedores que não confirmam
e-mail precisam de um e-mail verificado ou de senha para a reautenticação das
operações de gerenciamento de vínculos.

### Testes da integração

Use um banco PostgreSQL de testes isolado. Os testes funcionais exercitam as
URLs reais do allauth e simulam somente as respostas externas do Google:

```bash
uv run python manage.py test apps.user.tests apps.core.tests.functional.test_features --noinput
node --test --test-isolation=none apps/core/tests/js/*.test.cjs
```

As credenciais dos testes são fictícias; eles não exigem cliente OAuth real nem
acesso ao Google. A verificação manual do consentimento e do retorno em produção
continua necessária após configurar as credenciais do ambiente.
