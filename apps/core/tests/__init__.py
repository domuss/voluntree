"""Massa e relógio comuns aos testes dos apps; nenhuma lógica da aplicação."""

from datetime import datetime, timedelta
from importlib import import_module
from types import SimpleNamespace
from unittest.mock import patch
from zoneinfo import ZoneInfo

from django.apps import apps
from django.db import connection
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone

from apps.organization.models import Event, Organization
from apps.user.models import User
from apps.volunteer.models import Volunteer


T0 = datetime(2030, 5, 14, 9, tzinfo=ZoneInfo("America/Fortaleza"))
PASSWORD = "V0luntree!Teste2030"


def case(identifier, variation="unica"):
    """Mantém o ID da spec na descrição exibida pelo unittest padrão."""
    def decorate(method):
        method.__doc__ = f"{identifier} / {variation}"
        return method
    return decorate


class WithoutExampleDataMixin:
    """Isola as fixtures dos testes da carga de demonstração do deploy."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # O TestCase já abriu sua transação: a limpeza é revertida ao final
        # da classe e não interfere nos testes específicos da migration.
        extra = import_module("apps.core.migrations.0003_more_example_events")
        extra.remove_extra_events(apps, SimpleNamespace(connection=connection))
        migration = import_module("apps.core.migrations.0002_example_data")
        migration.remove_examples(apps, SimpleNamespace(connection=connection))


class ScenarioMixin(WithoutExampleDataMixin):
    password = PASSWORD

    def setUp(self):
        super().setUp()
        self.settings_override = override_settings(
            PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"],
            MAILERS={"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}},
        )
        self.settings_override.enable()
        self.addCleanup(self.settings_override.disable)
        self.clock = self.enterContext(patch("django.utils.timezone.now", return_value=T0))
        clock = self.clock

        class TemplateDateTime(datetime):
            @classmethod
            def now(cls, tz=None):
                value = clock.return_value
                return value.astimezone(tz) if tz else value.replace(tzinfo=None)

        self.enterContext(patch("django.template.defaulttags.datetime", TemplateDateTime))
        self.casa = self.make_user("casa", "Casa Amiga", "ong@example.com")
        self.vizinha = self.make_user("vizinha", "ONG Vizinha", "vizinha@example.com")
        self.clara = self.make_user("clara", "Clara Almeida", "clara@example.com")
        self.joao = self.make_user("joao", "João Silva", "joao@example.com")
        self.org = Organization.objects.create(user=self.casa, cnpj="11.222.333/0001-81")
        self.other_org = Organization.objects.create(user=self.vizinha, cnpj="11.444.777/0001-61")
        Volunteer.objects.create(user=self.clara, cpf="529.982.247-25")
        Volunteer.objects.create(user=self.joao, cpf="111.444.777-35")
        self.admin = User.objects.create_superuser(
            username="admin", name="Administradora", email="admin@example.com", password=self.password,
        )
        self.sem_perfil = self.make_user("sem_perfil", "Sem perfil", "semperfil@example.com")
        self.event = Event.objects.create(
            title="Mutirão", description="Limpeza da praça", local="Praça Central",
            event_date=T0 + timedelta(days=7), spots=10, duration=2,
        )
        self.event.organizers.add(self.org)
        self.other_event = Event.objects.create(
            title="Campanha", description="Doação de alimentos", local="Centro Comunitário",
            event_date=T0 + timedelta(days=8), spots=10, duration=4,
        )
        self.other_event.organizers.add(self.other_org)

    def make_user(self, username, name=None, email=None, **kwargs):
        return User.objects.create_user(
            username=username, name=name or username,
            email=email or f"{username}@example.com", password=self.password, **kwargs,
        )

    def event_data(self, **overrides):
        data = {
            "title": "Novo evento", "description": "Limpeza da praça", "local": "Praça Central",
            "event_date": timezone.localtime(self.clock.return_value + timedelta(days=7)).strftime("%Y-%m-%dT%H:%M"),
            "spots": 10, "duration": 2, "organizers": [],
            "continue_editing": False, "create_more": False, "check_in_activated": False,
        }
        data.update(overrides)
        return data

    def signup_data(self, kind="volunteer", **overrides):
        data = {
            "name": "Novo Cadastro", "username": "novo", "email": "novo@example.com",
            "password1": self.password, "password2": self.password,
        }
        data.update({"cpf": "93541134780"} if kind == "volunteer" else {"cnpj": "12345678000195"})
        data.update(overrides)
        return data

    def url(self, name, *args, **kwargs):
        return reverse(name, args=args or None, kwargs=kwargs or None)
