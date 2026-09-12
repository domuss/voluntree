from enum import unique
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    name = models.CharField(max_length=255, default="", blank=True)
    email = models.EmailField(unique=True, verbose_name="E-mail")
    photo_url = models.URLField(
        null=True, blank=True, unique=True, verbose_name="URL da foto do usuário"
    )
    facebook_id = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        unique=True,
        verbose_name="ID do Facebook do usuário",
    )
    google_id = models.CharField(
        max_length=200,
        null=True,
        blank=True,
        unique=True,
        verbose_name="ID do Google do usuário",
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "name"]

    class Meta(AbstractUser.Meta):
        verbose_name = "Usuário"
        verbose_name_plural = "Usuários"
        ordering = ["first_name", "last_name"]

    def __str__(self):
        return self.name

    @property
    def is_organization(self):
        return hasattr(self, "organization")
