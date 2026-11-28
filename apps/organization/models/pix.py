from django.db import models


class OrganizationPix(models.Model):
    organization = models.OneToOneField(
        "organization.Organization", on_delete=models.CASCADE, related_name="pix_donation"
    )
    key = models.CharField("Chave Pix", max_length=255)
    beneficiary = models.CharField("Nome do beneficiário", max_length=255)

    @property
    def has_complete_data(self):
        return bool(self.key.strip() and self.beneficiary.strip())
