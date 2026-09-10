from django.db import models

from apps.user.models import User
from localflavor.br import models as lmodels


class Organization(User):
    cnpj = lmodels.BRCNPJField(unique=True)

    class Meta(User.Meta):
        verbose_name = "Organização"
        verbose_name_plural = "Organizações"
