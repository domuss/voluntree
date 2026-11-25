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
