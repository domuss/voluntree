"""Verifica a massa com os modelos históricos usados durante o migrate."""

from importlib import import_module
from types import SimpleNamespace

from django.contrib.auth.hashers import check_password, make_password
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.db.models import Count, F
from django.test import TestCase, override_settings, tag
from localflavor.br.forms import BRCNPJField, BRCPFField


migration = import_module("apps.core.migrations.0002_example_data")
extra = import_module("apps.core.migrations.0003_more_example_events")


@tag("unit")
@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ExampleDataMigrationTests(TestCase):
    def setUp(self):
        self.apps = MigrationExecutor(connection).loader.project_state(
            [("core", "0002_example_data")]
        ).apps
        self.editor = SimpleNamespace(connection=connection)
        extra.remove_extra_events(self.apps, self.editor)
        migration.remove_examples(self.apps, self.editor)

    def model(self, app, name):
        return self.apps.get_model(app, name).objects

    def counts(self):
        return {
            name: self.model(app, name).count()
            for app, name in (
                ("user", "User"), ("organization", "Organization"),
                ("organization", "Event"), ("volunteer", "Volunteer"),
                ("volunteer", "Subscription"), ("volunteer", "EventInterest"),
                ("user", "Follow"), ("social", "Post"),
                ("social", "Comment"), ("social", "PostLike"),
            )
        }

    def test_popula_relacoes_documentos_validos_e_senhas_sem_privilegios(self):
        migration.populate(self.apps, self.editor)
        self.assertEqual(self.counts(), {
            "User": 26, "Organization": 6, "Event": 10, "Volunteer": 20,
            "Subscription": 83, "EventInterest": 20, "Follow": 40,
            "Post": 6, "Comment": 12, "PostLike": 18,
        })
        for user in self.model("user", "User").all():
            self.assertTrue(check_password(migration.PASSWORD, user.password))
            self.assertTrue(user.is_active)
            self.assertFalse(user.is_staff or user.is_superuser)
        for volunteer in self.model("volunteer", "Volunteer").all():
            BRCPFField().clean(volunteer.cpf)
        for organization in self.model("organization", "Organization").all():
            BRCNPJField().clean(organization.cnpj)
        events = self.model("organization", "Event")
        self.assertFalse(events.filter(organizers__isnull=True).exists())
        self.assertFalse(events.annotate(total=Count("subscriptions")).filter(total__gt=F("spots")).exists())
        self.assertEqual(events.filter(check_in_activated=True).count(), 1)
        subscriptions = self.model("volunteer", "Subscription")
        self.assertFalse(subscriptions.filter(created_at__gte=F("event__event_date")).exists())
        self.assertTrue(subscriptions.filter(showed_up_at__isnull=False).exists())
        self.assertFalse(
            self.model("social", "Comment").exclude(parent=None).exclude(post_id=F("parent__post_id")).exists()
        )

    def test_reexecucao_nao_duplica_nem_redefine_senha_ou_datas(self):
        migration.populate(self.apps, self.editor)
        counts = self.counts()
        users = self.model("user", "User")
        user = users.get(username="demo_voluntario1")
        users.filter(pk=user.pk).update(password=make_password("SenhaAlterada!"))
        events = list(self.model("organization", "Event").values_list("pk", "event_date"))
        migration.populate(self.apps, self.editor)
        self.assertEqual(self.counts(), counts)
        user.refresh_from_db()
        self.assertTrue(check_password("SenhaAlterada!", user.password))
        self.assertEqual(list(self.model("organization", "Event").values_list("pk", "event_date")), events)

    def test_reverte_e_reaplica_preservando_dados_alheios(self):
        user = self.model("user", "User").create(
            username="demo_voluntario99", email="demo_voluntario99@example.com", name="Conta existente"
        )
        volunteer = self.model("volunteer", "Volunteer").create(user=user, cpf="529.982.247-25")
        event = self.model("organization", "Event").create(
            title="Ação existente", slug="acao-existente", event_date=user.date_joined,
            local="Praça", description="Evento real", spots=5, duration=2,
        )
        subscription = self.model("volunteer", "Subscription").create(volunteer=volunteer, event=event)
        original = self.counts()
        migration.populate(self.apps, self.editor)
        migration.remove_examples(self.apps, self.editor)
        self.assertEqual(self.counts(), original)
        self.assertTrue(self.model("user", "User").filter(pk=user.pk).exists())
        self.assertTrue(self.model("organization", "Event").filter(pk=event.pk).exists())
        self.assertTrue(self.model("volunteer", "Subscription").filter(pk=subscription.pk).exists())
        migration.populate(self.apps, self.editor)
        self.assertEqual(self.model("user", "User").count(), original["User"] + 26)
