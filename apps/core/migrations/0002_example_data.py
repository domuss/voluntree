"""Dados de demonstração aplicados automaticamente no deploy pelo migrate."""

from datetime import timedelta

from django.contrib.auth.hashers import make_password
from django.db import migrations
from django.db.models import Q
from django.utils import timezone
from django.utils.text import slugify


PASSWORD = "Voluntree!Demo2026"
VOLUNTEERS = (
    "Ana Silva", "Bruno Souza", "Carla Oliveira", "Diego Santos",
    "Eduarda Pereira", "Felipe Lima", "Gabriela Costa", "Henrique Ferreira",
    "Isabela Almeida", "João Rodrigues", "Karina Nascimento", "Lucas Carvalho",
    "Mariana Gomes", "Nicolas Martins", "Olívia Ribeiro", "Pedro Silva",
    "Rafaela Souza", "Samuel Oliveira", "Tatiane Santos", "Vinícius Pereira",
)
ORGANIZATIONS = (
    "Mãos Solidárias", "Instituto Verde Vida", "Amigos dos Animais",
    "Projeto Alfabetizar", "Cozinha Comunitária", "Rede Cuidar",
)
# Título, endereço, vagas, duração em horas e dias a partir da aplicação.
EVENTS = (
    ("Mutirão de limpeza da praia", "Av. Beira Mar, 1000 - Fortaleza", 30, 4, -14),
    ("Distribuição de marmitas", "Praça do Ferreira - Fortaleza", 15, 3, -7),
    ("Feira de adoção de pets", "Parque do Cocó - Fortaleza", 20, 6, 0),
    ("Reforço escolar de matemática", "Centro Comunitário do Benfica", 10, 2, 7),
    ("Plantio de mudas nativas", "Parque Rachel de Queiroz - Fortaleza", 40, 5, 10),
    ("Arrecadação de agasalhos", "Terminal Rodoviário - Fortaleza", 12, 4, 14),
    ("Oficina de leitura para crianças", "Biblioteca Pública Estadual do Ceará", 8, 2, 21),
    ("Campanha de doação de sangue", "Hemocentro Regional - Fortaleza", 25, 3, 28),
    ("Visita ao lar de idosos", "Lar São Vicente de Paulo - Fortaleza", 12, 3, 35),
    ("Reforma da horta comunitária", "Rua das Flores, 45 - Fortaleza", 18, 6, 42),
)


def document(base, weights):
    """Gera documentos fictícios determinísticos com dígitos verificadores válidos."""
    digits = [int(value) for value in base]
    for sequence in weights:
        remainder = sum(value * weight for value, weight in zip(digits, sequence)) % 11
        digits.append(0 if remainder < 2 else 11 - remainder)
    return "".join(map(str, digits))


def identities():
    return [
        f"demo_{kind}{index}"
        for kind, names in (("voluntario", VOLUNTEERS), ("ong", ORGANIZATIONS))
        for index in range(1, len(names) + 1)
    ]


def event_title(title):
    return f"{title} (exemplo)"


def populate(apps, schema_editor):
    # Modelos históricos e alias da conexão mantêm a migration independente
    # de mudanças futuras nos modelos e do comando popular_banco.
    db = schema_editor.connection.alias
    User = apps.get_model("user", "User")
    Organization = apps.get_model("organization", "Organization")
    Event = apps.get_model("organization", "Event")
    Volunteer = apps.get_model("volunteer", "Volunteer")
    Subscription = apps.get_model("volunteer", "Subscription")
    EventInterest = apps.get_model("volunteer", "EventInterest")
    Follow = apps.get_model("user", "Follow")
    Post = apps.get_model("social", "Post")
    Comment = apps.get_model("social", "Comment")
    PostLike = apps.get_model("social", "PostLike")

    def account(username, name):
        first_name, _, last_name = name.partition(" ")
        user, _ = User.objects.using(db).get_or_create(
            username=username,
            email=f"{username}@example.com",
            defaults={
                "name": name, "first_name": first_name, "last_name": last_name,
                "password": lambda: make_password(PASSWORD),
                "is_active": True, "is_staff": False, "is_superuser": False,
            },
        )
        return user

    volunteers = []
    for index, name in enumerate(VOLUNTEERS, start=1):
        user = account(f"demo_voluntario{index}", name)
        cpf = document(str(900000000 + index), (range(10, 1, -1), range(11, 1, -1)))
        cpf = f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
        volunteer, _ = Volunteer.objects.using(db).get_or_create(user=user, defaults={"cpf": cpf})
        volunteers.append(volunteer)

    organizations = []
    for index, name in enumerate(ORGANIZATIONS, start=1):
        user = account(f"demo_ong{index}", name)
        cnpj = document(
            f"{90000000 + index}0001",
            ((5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2), (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)),
        )
        cnpj = f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"
        organization, _ = Organization.objects.using(db).get_or_create(user=user, defaults={"cnpj": cnpj})
        organizations.append(organization)

    now = timezone.now()
    morning = timezone.localtime(now).replace(hour=9, minute=0, second=0, microsecond=0)
    events = []
    for index, (title, address, spots, duration, days) in enumerate(EVENTS):
        title = event_title(title)
        event, created = Event.objects.using(db).get_or_create(
            slug=slugify(title), title=title,
            defaults={
                "local": address, "spots": spots, "duration": duration,
                "event_date": morning + timedelta(days=days),
                "description": (
                    f"Participe de {title}. Nossa equipe receberá os voluntários no local "
                    f"para uma atividade de aproximadamente {duration} horas. "
                    "Traga água e venha com roupas confortáveis. Dados fictícios de demonstração."
                ),
                "check_in_activated": days == 0,
            },
        )
        if created:
            event.organizers.add(organizations[index % len(organizations)])
            if index % 3 == 0:
                event.organizers.add(organizations[(index + 1) % len(organizations)])
        events.append(event)
        for offset in range(min(spots, 4 + index)):
            volunteer = volunteers[(index + offset) % len(volunteers)]
            subscription, subscribed = Subscription.objects.using(db).get_or_create(
                event=event, volunteer=volunteer,
                defaults={
                    "showed_up_at": event.event_date + timedelta(minutes=offset)
                    if days < 0 and offset % 2 == 0 else None,
                },
            )
            if subscribed:
                # Inscrições anteriores ao evento, inclusive nos exemplos passados.
                Subscription.objects.using(db).filter(pk=subscription.pk).update(
                    created_at=min(now, event.event_date - timedelta(days=3))
                )

    for index, volunteer in enumerate(volunteers):
        for offset in (0, 1):
            Follow.objects.using(db).get_or_create(
                follower_id=volunteer.user_id,
                followed_id=organizations[(index + offset) % len(organizations)].user_id,
            )
        EventInterest.objects.using(db).get_or_create(
            volunteer=volunteer, event=events[3 + index % 7]
        )

    for index, organization in enumerate(organizations):
        post, _ = Post.objects.using(db).get_or_create(
            author_id=organization.user_id,
            title=f"Conheça a {ORGANIZATIONS[index]} (exemplo)",
            defaults={
                "content": (
                    "Acreditamos que pequenas ações transformam a comunidade. "
                    f"Confira nosso evento: {events[index].title}. "
                    "Inscreva-se e participe das próximas ações! Publicação de demonstração."
                ),
            },
        )
        comment, _ = Comment.objects.using(db).get_or_create(
            post=post, author_id=volunteers[index].user_id, parent=None,
            content="Que iniciativa bacana! Como posso ajudar nas próximas ações?",
        )
        Comment.objects.using(db).get_or_create(
            post=post, author_id=organization.user_id, parent=comment,
            content="Confira as vagas nos nossos eventos. Será um prazer receber você!",
        )
        for offset in range(3):
            PostLike.objects.using(db).get_or_create(
                post=post, user_id=volunteers[(index + offset) % len(volunteers)].user_id
            )


def remove_examples(apps, schema_editor):
    db = schema_editor.connection.alias
    User = apps.get_model("user", "User")
    Event = apps.get_model("organization", "Event")
    Subscription = apps.get_model("volunteer", "Subscription")
    accounts = Q(pk__in=[])
    for username in identities():
        accounts |= Q(username=username, email=f"{username}@example.com")
    users = User.objects.using(db).filter(accounts)
    events = Event.objects.using(db).filter(
        slug__in=[slugify(event_title(event[0])) for event in EVENTS],
        organizers__user__in=users,
    )
    # PROTECT exige remover inscrições antes dos eventos e dos voluntários.
    Subscription.objects.using(db).filter(
        Q(event__in=events) | Q(volunteer__user__in=users)
    ).delete()
    events.delete()
    # Perfis, interesses, seguidores e conteúdo social são removidos por CASCADE.
    users.delete()


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0001_unaccent_extension"),
        ("organization", "0013_event_check_in_activated"),
        ("volunteer", "0005_eventinterest"),
        ("user", "0004_follow"),
        ("social", "0003_post_archived_at_post_updated_at_comment_postlike"),
    ]

    operations = [migrations.RunPython(populate, remove_examples)]
