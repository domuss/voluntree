# E-mail, confirmação de identidade e recuperação de acesso

O login com Google e o envio de e-mails são integrações independentes no
Voluntree. O Google confirma a identidade pelo fluxo OAuth; o serviço de e-mail
entrega mensagens que o próprio Voluntree precisa enviar aos usuários.

## O que cada configuração faz

| Configuração | Finalidade |
| --- | --- |
| `GOOGLE_LOGIN_ENABLED` | Habilita o login com Google. |
| `GOOGLE_CLIENT_ID` e `GOOGLE_CLIENT_SECRET` | Identificam o aplicativo OAuth cadastrado no Google Cloud. |
| `MAILERS` | Define como o Django entrega e-mails: backend e opções de conexão, como servidor SMTP, porta e credenciais. |
| `DEFAULT_FROM_EMAIL` | Define o remetente das mensagens enviadas pelo allauth, por exemplo `Voluntree <contato@example.com>`. |

As credenciais OAuth não configuram uma caixa postal nem autorizam o envio de
e-mails. O nome e o e-mail recebidos do Google são dados da identidade do usuário;
as mensagens de confirmação e recuperação são enviadas pelo Voluntree, com o
remetente autorizado no serviço de e-mail escolhido.

O Django permite trocar o backend de console por SMTP ou outro serviço de
entrega. Consulte a [documentação de envio de e-mail do Django 6.1](https://docs.djangoproject.com/en/6.1/topics/email/#configuring-email).

## Quando o envio de e-mail é necessário

| Ação | Dependência de entrega de e-mail pelo Voluntree |
| --- | --- |
| Entrar com Google já vinculado | O login normal usa OAuth e não exige envio de mensagem pelo Voluntree. |
| Entrar com e-mail e senha | O login normal verifica a senha, sem enviar mensagem. |
| Confirmar novamente a identidade para gerenciar vínculos | Pode usar senha; contas sem senha dependem de código enviado a um e-mail verificado. |
| Recuperar a senha do Voluntree | O fluxo padrão envia um link de redefinição ao e-mail da conta. |
| Confirmar o e-mail do cadastro | Depende de envio se essa verificação for exigida; atualmente ela não é obrigatória no cadastro local. |

### Confirmação para gerenciar contas conectadas

O projeto usa `SOCIALACCOUNT_REAUTHENTICATION_REQUIRED=True`. Ao conectar ou
desconectar um provedor, o allauth pode exigir uma confirmação recente da
identidade. A confirmação tem validade padrão de cinco minutos.

Contas com senha podem confirmá-la. Contas criadas pelo Google começam sem
senha utilizável e podem confirmar por código enviado a um endereço verificado
no allauth. Esse código precisa chegar à caixa postal para que o usuário
conclua a operação. Uma conta sem senha e sem e-mail verificado não dispõe
dessas duas opções de reautenticação.

O código confirma uma operação de gerenciamento da conta. Ele não associa
automaticamente identidades com e-mails iguais: a vinculação continua exigindo
autenticação na conta existente. Também continua bloqueada a remoção do último
vínculo quando a conta não possui senha.

### Recuperação de senha

As URLs do allauth já estão incluídas no projeto. A recuperação está disponível
em `/accounts/password/reset/`; o usuário informa o e-mail, recebe o link e
define uma nova senha do Voluntree. O envio real depende do serviço configurado
em `MAILERS`.

A tela de login personalizada ainda não apresenta um link visível de
“Esqueci minha senha”. A rota existe e pode ser acessada diretamente; adicionar
esse atalho à interface é uma melhoria pendente de navegação.

A redefinição altera a senha local do Voluntree. A recuperação da conta ou da
senha do Google é feita no próprio Google. Para usar a recuperação local por
e-mail, o usuário precisa ter acesso à caixa postal cadastrada.

### Confirmação de e-mail no cadastro

A configuração atual é `ACCOUNT_EMAIL_VERIFICATION="none"`, preservando o
comportamento anterior do cadastro local. O estado de verificação retornado
pelo provedor social é mantido; o projeto não marca indiscriminadamente todos
os endereços como verificados.

Configurar SMTP não torna a confirmação de cadastro obrigatória. Exigir essa
etapa seria uma mudança separada na política de autenticação, com configuração,
interface e testes próprios. As opções estão na
[documentação de configuração do allauth](https://docs.allauth.org/en/latest/account/configuration.html).

## Desenvolvimento: mensagens no console

Sem a variável `MAILERS`, o projeto usa
`django.core.mail.backends.console.EmailBackend`. Sem `DEFAULT_FROM_EMAIL`, o
remetente é `webmaster@localhost`.

As mensagens e os códigos aparecem no terminal ou nos logs do processo que
executa o Django. Nenhuma mensagem é entregue à caixa postal. Isso permite
inspecionar os fluxos em desenvolvimento, mas não atende usuários em produção.

Não exponha esses logs: eles podem conter códigos e links de recuperação. Nos
testes automatizados, o backend em memória permite verificar as mensagens sem
enviar e-mails reais.

## Produção: configuração necessária

1. Escolha um serviço de envio e obtenha suas credenciais SMTP.
2. Autorize o remetente ou domínio conforme as exigências desse serviço.
3. Configure as variáveis no ambiente da aplicação. Os valores abaixo são
   exemplos fictícios para um arquivo `.env`:

   ```dotenv
   MAILERS='{"default":{"BACKEND":"django.core.mail.backends.smtp.EmailBackend","OPTIONS":{"host":"smtp.example.com","port":587,"username":"USUARIO_SMTP","password":"SEGREDO_SMTP","use_tls":true,"timeout":10}}}'
   DEFAULT_FROM_EMAIL="Voluntree <contato@example.com>"
   ```

   `MAILERS` é um JSON que o projeto lê com `env.json`. No painel de variáveis
   de um serviço de hospedagem, informe o JSON como valor, sem as aspas simples
   externas usadas no exemplo de `.env`. Ajuste host, porta, autenticação e
   TLS/SSL conforme o serviço SMTP; não habilite TLS e SSL simultaneamente.

4. Reinicie a aplicação para carregar as variáveis. Nenhuma migration é
   necessária apenas para alterar as configurações de envio.
5. Confira domínio público, HTTPS e proxy, quando houver, para que os links de
   recuperação apontem para o endereço correto da aplicação.
6. Valide a entrega real antes de considerar confirmação e recuperação prontas.

As credenciais SMTP devem ficar nas variáveis de ambiente ou no gerenciador de
segredos da hospedagem. Não as grave no Git. O remetente é um endereço
autorizado pelo serviço de envio; não precisa ser o mesmo usado pelo usuário
para entrar no Google.

## Validação e pendências

Depois de configurar o serviço, valide com contas e caixas postais controladas:

- Solicite a recuperação em `/accounts/password/reset/`, confira a entrega e o
  domínio do link, defina uma nova senha e teste o acesso local.
- Use uma conta social sem senha e com e-mail verificado. Em **Contas
  conectadas**, inicie uma vinculação que solicite reautenticação, receba o
  código, confirme e confira se a operação foi concluída.
- Confira também rejeição de código incorreto e bloqueio de remoção do último
  vínculo sem senha. Inspecione erros de entrega e a pasta de spam quando uma
  mensagem não chegar.

O código de integração e os testes com envio simulado já existem. A entrega
SMTP real e o fluxo de recuperação completo com uma caixa postal real ainda
precisam ser configurados e validados no ambiente de destino. Este documento
não habilita o serviço de e-mail, não altera a política de confirmação do
cadastro e não registra uma validação de entrega real como concluída.

Para a configuração do cliente Google e das migrations da integração, consulte
o [guia de autenticação no README](../README.md#autenticação-local-e-google-django-allauth).
