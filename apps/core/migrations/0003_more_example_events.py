"""Amplia a agenda de demonstração sem redefinir contas ou eventos existentes."""

from datetime import timedelta

from django.db import migrations
from django.db.models import Q
from django.utils import timezone
from django.utils.text import slugify


# Títulos reservados à demonstração, por organização demo_ong1 até demo_ong6.
AGENDAS = (
    ("Centro de Apoio às Famílias - Fortaleza", (
        "Encontro de acolhimento de voluntários", "Montagem de kits de higiene",
        "Oficina de cidadania", "Mutirão de apoio às famílias",
        "Campanha de cestas básicas", "Dia da solidariedade",
    )),
    ("Parque Rachel de Queiroz - Fortaleza", (
        "Introdução à educação ambiental", "Oficina de compostagem",
        "Plantio de árvores no bairro", "Recuperação de trilhas",
        "Mutirão de coleta seletiva", "Mobilização pela preservação do Cocó",
    )),
    ("Abrigo de Animais do Cocó - Fortaleza", (
        "Encontro de protetores de animais", "Oficina de cuidados com pets",
        "Arrecadação de ração", "Mutirão de limpeza do abrigo",
        "Campanha de vacinação de animais", "Grande feira de adoção responsável",
    )),
    ("Biblioteca Comunitária do Benfica - Fortaleza", (
        "Encontro de mediadores de leitura", "Organização de biblioteca comunitária",
        "Oficina de alfabetização de adultos", "Contação de histórias na praça",
        "Campanha de doação de livros", "Festival de leitura comunitária",
    )),
    ("Cozinha Comunitária do Centro - Fortaleza", (
        "Encontro de voluntários da cozinha", "Oficina de alimentação saudável",
        "Preparo de refeições comunitárias", "Mutirão de montagem de marmitas",
        "Arrecadação de alimentos", "Grande almoço solidário",
    )),
    ("Centro Comunitário de Messejana - Fortaleza", (
        "Encontro de agentes de cuidado", "Oficina de escuta e acolhimento",
        "Visita a famílias da comunidade", "Mutirão de apoio a idosos",
        "Campanha de saúde preventiva", "Dia comunitário do cuidado",
    )),
)
# Dias, inscrições e duração. Cada evento tem 20 vagas.
LEVELS = ((45, 0, 2), (60, 5, 3), (90, 10, 2), (120, 15, 4), (150, 19, 3), (180, 20, 5))
DESCRIPTION = (
    "Participe de {title}. Uma atividade voluntária de aproximadamente {duration} horas. "
    "Traga água e venha com roupas confortáveis. "
    "Evento fictício da agenda ampliada de demonstração do Voluntree."
)


def event_specs():
    for organization_index, (address, titles) in enumerate(AGENDAS, start=1):
        for stage, (title, (days, subscriptions, duration)) in enumerate(zip(titles, LEVELS)):
            title = f"{title} (exemplo)"
            yield {
                "organization_index": organization_index, "stage": stage,
                "title": title, "slug": slugify(title), "local": address,
                "days": days + (organization_index - 1) * 2,
                "subscriptions": subscriptions, "duration": duration,
                "description": DESCRIPTION.format(title=title, duration=duration),
            }


def populate(apps, schema_editor):
    db = schema_editor.connection.alias
    Organization = apps.get_model("organization", "Organization")
    Event = apps.get_model("organization", "Event")
    Volunteer = apps.get_model("volunteer", "Volunteer")
    Subscription = apps.get_model("volunteer", "Subscription")

    identities = Q(pk__in=[])
    for index in range(1, 21):
        identities |= Q(
            user__username=f"demo_voluntario{index}",
            user__email=f"demo_voluntario{index}@example.com",
        )
    volunteer_ids = list(Volunteer.objects.using(db).filter(identities).order_by("pk").values_list("pk", flat=True))
    organizations = {}
    for index in range(1, len(AGENDAS) + 1):
        organizations[index] = Organization.objects.using(db).filter(
            user__username=f"demo_ong{index}", user__email=f"demo_ong{index}@example.com",
        ).first()

    morning = timezone.localtime(timezone.now()).replace(hour=9, minute=0, second=0, microsecond=0)
    for spec in event_specs():
        organization = organizations[spec["organization_index"]]
        if organization is None:
            continue
        # Uma colisão de título ou slug também deve preservar o registro existente.
        if Event.objects.using(db).filter(Q(title=spec["title"]) | Q(slug=spec["slug"])).exists():
            continue
        event = Event.objects.using(db).create(
            title=spec["title"], slug=spec["slug"], local=spec["local"], spots=20,
            duration=spec["duration"], description=spec["description"],
            event_date=morning + timedelta(days=spec["days"]),
            check_in_activated=False, canceled=False,
        )
        event.organizers.add(organization)
        count = min(spec["subscriptions"], len(volunteer_ids))
        offset = (spec["organization_index"] - 1) * 3 + spec["stage"]
        Subscription.objects.using(db).bulk_create([
            Subscription(event_id=event.pk, volunteer_id=volunteer_ids[(offset + index) % len(volunteer_ids)])
            for index in range(count)
        ])


def remove_extra_events(apps, schema_editor):
    db = schema_editor.connection.alias
    Event = apps.get_model("organization", "Event")
    Subscription = apps.get_model("volunteer", "Subscription")
    for spec in event_specs():
        events = Event.objects.using(db).filter(
            title=spec["title"], slug=spec["slug"], description=spec["description"],
            organizers__user__username=f'demo_ong{spec["organization_index"]}',
            organizers__user__email=f'demo_ong{spec["organization_index"]}@example.com',
        )
        Subscription.objects.using(db).filter(event__in=events).delete()
        events.delete()


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0002_example_data"),
        ("organization", "0014_event_canceled"),
    ]

    operations = [migrations.RunPython(populate, remove_extra_events)]
