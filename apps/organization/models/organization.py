from django.db import models
from localflavor.br import models as lmodels
from django.conf import settings


class Organization(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="organization", null = True)
    cnpj = lmodels.BRCNPJField(unique=True)

    class Meta():
        verbose_name = "Organização"
        verbose_name_plural = "Organizações"

    def __str__(self):
        return self.user.name
