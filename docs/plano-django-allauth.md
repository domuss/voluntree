# Login social com django-allauth

## Objetivo e decisões

Adicionar Google ao Voluntree, mantendo login e cadastro com senha. Permitir cadastro social de voluntários e organizações, exigindo CPF ou CNPJ antes de criar a conta. Contas existentes só serão vinculadas após autenticação no Voluntree.

**O admin não é obrigatório.** O allauth aceita configuração em `settings.py`, usando `SOCIALACCOUNT_PROVIDERS`, ou registros `SocialApp` no banco. Usaremos código com credenciais em variáveis de ambiente. Não configuraremos o mesmo provedor pelos dois caminhos. [Documentação oficial](https://docs.allauth.org/en/latest/socialaccount/provider_configuration.html).

Exemplo da configuração pretendida:

```python
SOCIALACCOUNT_PROVIDERS = {
    "google": {
        "APPS": [{
            "client_id": env("GOOGLE_CLIENT_ID"),
            "secret": env("GOOGLE_CLIENT_SECRET"),
            "key": "",
        }],
        "SCOPE": ["profile", "email"],
        "AUTH_PARAMS": {"access_type": "online"},
        "OAUTH_PKCE_ENABLED": True,
    },
}
```

O cadastro do aplicativo no Google Cloud continua necessário para obter as credenciais e registrar as URLs de retorno. [Configuração do Google](https://docs.allauth.org/en/latest/socialaccount/providers/google.html).

## Integração com a autenticação atual

- Adicionar `django-allauth[socialaccount]`, fixar a versão resolvida no `uv.lock` e validar com Python 3.14 e Django 6.1.1 usados pelo projeto.
- Configurar apps `allauth`, `account`, `socialaccount` e Google, o `AccountMiddleware` e apenas `allauth.account.auth_backends.AuthenticationBackend` em `AUTHENTICATION_BACKENDS`. Configurar `ACCOUNT_LOGIN_METHODS = {"email"}`, preservando o campo `username` como identificador público obrigatório no cadastro.
- Centralizar login, logout e cadastro com senha nas views e nos formulários do allauth, preservando as URLs públicas existentes e adaptando os templates ao visual atual. Remover o login manual das views de cadastro; deixar o allauth concluir a autenticação.
- Estender os formulários de cadastro do allauth somente com as regras de domínio: nome, escolha de perfil, CPF/CNPJ e criação atômica do perfil. Compartilhar essas validações entre cadastro com senha e social, preservando as regras de senha existentes.
- Disponibilizar as rotas allauth sob `/accounts/` e manter as URLs locais como entradas para os mesmos fluxos, preservando um `next` seguro. Toda rota de cadastro, inclusive a genérica do allauth, deverá exigir perfil e documento; nenhuma poderá criar um usuário incompleto.
- Proteger a entrada do admin com `secure_admin_login`, conforme a orientação oficial do allauth, preservando as verificações de usuário ativo e de permissão de administrador.
- Validar a integração com `LoginRequiredMiddleware`, liberando apenas as etapas públicas necessárias à autenticação e ao cadastro.

Configuração de autenticação pretendida:

```python
AUTHENTICATION_BACKENDS = [
    "allauth.account.auth_backends.AuthenticationBackend",
]
ACCOUNT_LOGIN_METHODS = {"email"}
```

O backend do allauth herda de `ModelBackend`, incluindo o suporte às permissões do Django, e autentica contas com senha. O login social é processado pelos fluxos de `socialaccount`. Não é necessário manter um segundo backend para ter os dois métodos de acesso. Usar apenas esse backend também é a configuração apresentada no [guia de instalação atual](https://docs.allauth.org/en/latest/installation/quickstart.html). A proteção do admin segue a [orientação oficial de integração](https://docs.allauth.org/en/latest/common/admin.html).

As alterações ficam concentradas em `config/settings.py`, `config/urls.py` e `apps/user`, além das dependências e documentação.

## Cadastro e vinculação

**Primeiro acesso pelo Google**

1. Exibir “Continuar com Google” no login e nos dois cadastros, usando POST com CSRF.
2. Após o retorno, solicitar a conclusão do cadastro: tipo de perfil, nome, nome de usuário e CPF ou CNPJ. Nos cadastros específicos, trazer o tipo previamente selecionado.
3. Reaproveitar as validações existentes de documentos, unicidade e normalização do e-mail.
4. Criar usuário, perfil e vínculo social em uma única transação, somente após formulário válido. A conta social terá senha inutilizável, sem senha gerada automaticamente.
5. Concluir a autenticação e retornar ao destino interno solicitado ou à página inicial.

Usar `SOCIALACCOUNT_AUTO_SIGNUP=False` e extensões dos formulários/adaptadores oficiais, compartilhadas entre provedores e limitadas às regras de domínio. Mapear o nome recebido para `User.name`, permitindo sua revisão no cadastro. Não criar backend próprio nem reimplementar autenticação, OAuth ou gerenciamento de sessão.

**Contas existentes**

- Manter desativadas a autenticação e a vinculação automáticas por coincidência de e-mail.
- Quando houver conflito, orientar o usuário a entrar na conta existente e acessar **Contas conectadas**.
- Criar essa página privada, acessível pelo menu da conta e pelo próprio perfil, com ações de conectar e desconectar provedores.
- Exigir sessão autenticada para conectar e usar a proteção de reautenticação do allauth para alterações de vínculos.
- Impedir conexão de identidade já vinculada a outro usuário e desconexão do último método de acesso.
- Não substituir nome, e-mail ou perfil de contas existentes pelos dados recebidos do provedor.

Esses controles utilizarão os fluxos do allauth, sem implementar OAuth manualmente. [Configurações de contas sociais](https://docs.allauth.org/en/latest/socialaccount/configuration.html).

## Preparação para outros provedores e operação

- Renderizar botões a partir dos provedores efetivamente configurados, com um componente reutilizável. Habilitar outro provedor exigirá sua configuração e credenciais, sem duplicar cadastro ou vinculação.
- Usar `SocialAccount` como identidade externa. Preservar os campos legados `google_id` e `facebook_id`, sem criar novos vínculos por eles.
- Manter e-mail obrigatório e único, sem marcar indiscriminadamente como verificados os endereços retornados por futuros provedores. Preservar a política atual de verificação do cadastro local.
- Solicitar somente perfil e e-mail; não armazenar tokens de acesso ou atualização.
- Adaptar conclusão de cadastro, contas conectadas, cancelamento e erros ao visual atual.
- Adicionar `GOOGLE_LOGIN_ENABLED`, `GOOGLE_CLIENT_ID` e `GOOGLE_CLIENT_SECRET` à documentação e ao exemplo de ambiente. Desabilitado, o Google não será oferecido; habilitado com credenciais incompletas deverá produzir erro claro de configuração.
- Aplicar as migrations próprias do allauth. Não alterar os modelos de domínio nem exigir `django.contrib.sites` para esta configuração.
- Documentar callbacks de desenvolvimento e produção, como `/accounts/google/login/callback/`, consentimento e usuários de teste no Google Cloud.
- Documentar que sessões antigas vinculadas ao backend removido exigirão novo login após a implantação; contas, senhas e permissões existentes serão preservadas.

## Validação prevista

Usar os testes Django existentes, simulando as respostas externas:

- Cadastro social de voluntário e organização, documentos inválidos ou duplicados e conclusão obrigatória do perfil.
- Login posterior sem duplicar usuário, perfil ou vínculo.
- Conflito de e-mail sem associação automática; conexão autenticada e isolamento entre usuários.
- Usuário desativado, identidade já vinculada e bloqueio da remoção do último acesso.
- Cancelamento, falha do provedor, estado OAuth inválido, CSRF e rejeição de redirecionamento externo.
- Regressão do cadastro local, login por e-mail, logout, acesso protegido ao admin e permissões dos perfis, usando apenas o backend do allauth.
- Acesso direto às rotas alternativas de cadastro sem possibilidade de contornar a validação de perfil e documento; retorno seguro ao destino solicitado após login.
- Ausência de credenciais, botão desabilitado e renderização genérica com um segundo provedor simulado.
- Executar `manage.py check`, verificação de migrations e as suítes explícitas dos cinco apps em banco de testes isolado.

A validação real pelo Google dependerá das credenciais e dos callbacks configurados. Quando disponíveis, conferir cadastro, login e vinculação pela interface; registrar separadamente o que foi automatizado e o que foi verificado manualmente. Nenhuma implementação ou validação funcional foi executada nesta etapa de planejamento.
