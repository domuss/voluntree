from django.db import models


class EventInterest(models.Model):
    volunteer = models.ForeignKey("volunteer.Volunteer", on_delete=models.CASCADE, related_name="event_interests")
    event = models.ForeignKey("organization.Event", on_delete=models.CASCADE, related_name="interests")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]
        verbose_name = "Interesse em evento"
        verbose_name_plural = "Interesses em eventos"
        constraints = [models.UniqueConstraint(fields=["volunteer", "event"], name="unique_volunteer_event_interest")]

    def __str__(self):
        return f"{self.volunteer} - {self.event}"
