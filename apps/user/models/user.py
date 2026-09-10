from enum import unique

from django.db import models


class User(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nome")
    email = models.EmailField(unique=True, verbose_name="E-mail")
    username = models.CharField(
        max_length=100, unique=True, verbose_name="Nome de usuário"
    )
    password = models.CharField(max_length=100, verbose_name="Senha")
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

    class Meta:
        abstract = True
        ordering = ["name"]

    def __str__(self):
        return self.name
