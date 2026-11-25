"""Datas, ocupação, preservação e reversão da agenda complementar de exemplo."""

from datetime import datetime, timedelta, timezone as datetime_timezone
from importlib import import_module
from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth.hashers import make_password
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.db.models import Count, F
from django.test import TestCase, override_settings, tag
from django.utils import timezone


base = import_module("apps.core.migrations.0002_example_data")
extra = import_module("apps.core.migrations.0003_more_example_events")


@tag("unit")
@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class MoreExampleEventsMigrationTests(TestCase):
    def setUp(self):
        self.apps = MigrationExecutor(connection).loader.project_state(
            [("core", "0003_more_example_events")]
        ).apps
        self.editor = SimpleNamespace(connection=connection)
        self.now = datetime(2030, 5, 15, 1, 30, tzinfo=datetime_timezone.utc)
        self.clock = self.enterContext(patch("django.utils.timezone.now", return_value=self.now))
        extra.remove_extra_events(self.apps, self.editor)
        base.remove_examples(self.apps, self.editor)
        base.populate(self.apps, self.editor)
        self.original_ids = list(self.model("organization", "Event").values_list("pk", flat=True))
        self.extra_slugs = [spec["slug"] for spec in extra.event_specs()]

    def model(self, app, name):
        return self.apps.get_model(app, name).objects

    def new_events(self):
        return self.model("organization", "Event").filter(slug__in=self.extra_slugs)

    def snapshot(self):
        return {
            "users": list(self.model("user", "User").order_by("pk").values()),
            "events": list(self.model("organization", "Event").order_by("pk").values()),
            "subscriptions": list(self.model("volunteer", "Subscription").order_by("pk").values()),
        }

    def test_adiciona_36_eventos_e_414_inscricoes_preservando_carga_original(self):
        before = self.snapshot()
        extra.populate(self.apps, self.editor)
        self.assertEqual(self.model("organization", "Event").count(), 46)
        self.assertEqual(self.model("volunteer", "Subscription").count(), 497)
        self.assertEqual(self.model("user", "User").count(), 26)
        self.assertEqual(self.model("organization", "Organization").count(), 6)
        self.assertEqual(self.model("volunteer", "Volunteer").count(), 20)
        after = self.snapshot()
        self.assertEqual(after["users"], before["users"])
        self.assertEqual([e for e in after["events"] if e["id"] in self.original_ids], before["events"])
        self.assertEqual([s for s in after["subscriptions"] if s["event_id"] in self.original_ids], before["subscriptions"])
        events = self.new_events().annotate(total=Count("subscriptions"), volunteers=Count("subscriptions__volunteer", distinct=True))
        self.assertFalse(events.filter(total__gt=F("spots")).exists())
        self.assertFalse(events.exclude(total=F("volunteers")).exists())
        self.assertFalse(self.new_events().filter(canceled=True).exists())
        self.assertFalse(self.new_events().filter(check_in_activated=True).exists())
        subscriptions = self.model("volunteer", "Subscription").filter(event__in=self.new_events())
        self.assertFalse(subscriptions.filter(showed_up_at__isnull=False).exists())
        self.assertFalse(subscriptions.filter(created_at__gte=F("event__event_date")).exists())

    def test_cada_organizacao_tem_seis_niveis_de_ocupacao_e_datas_locais_distantes(self):
        extra.populate(self.apps, self.editor)
        # 01h30 UTC do dia 15 ainda é dia 14 no fuso de Fortaleza.
        self.assertEqual(timezone.localtime(self.now).day, 14)
        morning = timezone.localtime(self.now).replace(hour=9, minute=0, second=0, microsecond=0)
        for organization_index in range(1, 7):
            organization = self.model("organization", "Organization").get(user__username=f"demo_ong{organization_index}")
            events = self.new_events().filter(organizers=organization).order_by("event_date")
            self.assertEqual(events.count(), 6)
            for event, (days, expected_count, duration) in zip(events, extra.LEVELS):
                with self.subTest(organization=organization_index, title=event.title):
                    local_date = timezone.localtime(event.event_date)
                    self.assertEqual(local_date, morning + timedelta(days=days + (organization_index - 1) * 2))
                    self.assertEqual(local_date.hour, 9)
                    self.assertGreater(event.event_date, self.now + timedelta(days=44))
                    self.assertEqual(event.spots, 20)
                    self.assertEqual(event.duration, duration)
                    self.assertEqual(event.subscriptions.count(), expected_count)
                    self.assertEqual(event.organizers.count(), 1)

    def test_reexecucao_preserva_datas_contas_cancelamentos_e_desistencias(self):
        extra.populate(self.apps, self.editor)
        event = self.new_events().filter(subscriptions__isnull=False).first()
        self.model("organization", "Event").filter(pk=event.pk).update(
            event_date=self.now + timedelta(days=900), canceled=True,
        )
        event.subscriptions.first().delete()
        self.model("user", "User").filter(username="demo_ong1").update(
            name="Nome alterado", password=make_password("SenhaAlterada!"),
        )
        before = self.snapshot()
        self.clock.return_value = self.now + timedelta(days=100)
        extra.populate(self.apps, self.editor)
        self.assertEqual(self.snapshot(), before)

    def test_reversao_remove_so_carga_complementar_e_permite_reaplicar(self):
        user = self.model("user", "User").get(username="demo_voluntario1")
        volunteer = self.model("volunteer", "Volunteer").get(user=user)
        existing = self.model("organization", "Event").create(
            title="Evento personalizado", slug="evento-personalizado",
            description="Preservar", local="Praça", event_date=self.now,
            spots=10, duration=1, canceled=True,
        )
        organization = self.model("organization", "Organization").get(user__username="demo_ong1")
        existing.organizers.add(organization)
        self.model("volunteer", "Subscription").create(event=existing, volunteer=volunteer)
        before = self.snapshot()
        extra.populate(self.apps, self.editor)
        extra.remove_extra_events(self.apps, self.editor)
        extra.remove_extra_events(self.apps, self.editor)
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(list(existing.organizers.values_list("pk", flat=True)), [organization.pk])
        extra.populate(self.apps, self.editor)
        self.assertEqual(self.new_events().count(), 36)
        self.assertEqual(self.model("volunteer", "Subscription").count(), 498)

    def test_colisoes_de_titulo_slug_ou_identidade_preservam_eventos_existentes(self):
        organization = self.model("organization", "Organization").get(user__username="demo_ong1")
        for index, spec in enumerate(list(extra.event_specs())[:3]):
            event = self.model("organization", "Event").create(
                title=spec["title"] if index != 1 else "Título personalizado",
                slug=spec["slug"] if index != 0 else "slug-personalizado",
                description="Conteúdo existente", local="Praça", event_date=self.now,
                spots=10, duration=1,
            )
            event.organizers.add(organization)
        before = self.snapshot()
        extra.populate(self.apps, self.editor)
        self.assertEqual(self.model("organization", "Event").count(), 46)
        extra.remove_extra_events(self.apps, self.editor)
        self.assertEqual(self.snapshot(), before)

    def test_perfil_de_organizacao_removido_nao_e_recriado(self):
        self.model("organization", "Organization").filter(user__username="demo_ong1").delete()
        extra.populate(self.apps, self.editor)
        self.assertEqual(self.new_events().count(), 30)
        self.assertEqual(self.model("organization", "Organization").count(), 5)
        self.assertEqual(self.model("user", "User").count(), 26)

    def test_ausencia_de_voluntarios_nao_cria_contas_nem_inscricoes_invalidas(self):
        self.model("volunteer", "Subscription").all().delete()
        self.model("user", "User").filter(username__startswith="demo_voluntario").delete()
        extra.populate(self.apps, self.editor)
        self.assertEqual(self.new_events().count(), 36)
        self.assertEqual(self.model("volunteer", "Subscription").count(), 0)
        self.assertEqual(self.model("user", "User").count(), 6)
