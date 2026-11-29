from django.db import models


class Subscription(models.Model):
    volunteer = models.ForeignKey(
        "volunteer.Volunteer",
        on_delete=models.PROTECT,
        related_name="subscriptions",
        verbose_name="Voluntário",
    )

    event = models.ForeignKey(
        "organization.Event",
        on_delete=models.PROTECT,
        related_name="subscriptions",
        verbose_name="Evento",
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Inscrito em")

    showed_up_at = models.DateTimeField(
        verbose_name="Hora de comparecimento",
        help_text="Registrado no momento do credenciamento",
        null=True,
        blank=True,
    )

    @property
    def showed_up(self) -> bool:
        return self.showed_up_at is not None

    @property
    def can_generate_qr_code(self) -> bool:
        return self.event.check_in_activated and not self.event.canceled

    def __str__(self):
        return f"{self.event} - {self.volunteer}"

    class Meta:
        ordering = ["created_at"]
        verbose_name = "Inscrição"
        verbose_name_plural = "Inscrições"
        unique_together = ("volunteer", "event")
