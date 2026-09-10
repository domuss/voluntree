from apps.user.models.user import User

from localflavor.br import models as lmodels


class Volunteer(User):
    cpf = lmodels.BRCPFField(unique=True)

    class Meta(User.Meta):
        verbose_name = "Voluntário"
        verbose_name_plural = "Voluntários"
