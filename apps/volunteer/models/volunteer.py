from apps.user.models.user import User
from django.db import models
from localflavor.br import models as lmodels
from django.conf import settings

class Volunteer(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="volunteer", null = True)
    cpf = lmodels.BRCPFField(unique=True)

    class Meta(User.Meta):
        verbose_name = "Voluntário"
        verbose_name_plural = "Voluntários"

    def __str__(self):
        return self.user.username
