from enum import unique

from django.db import models
from django.urls import reverse
from django.utils.text import slugify

from apps.organization.models import Organization
from apps.volunteer.models import Volunteer, Subscription


class Event(models.Model):
    title = models.CharField(max_length=100, verbose_name="Título", unique=True)
    event_date = models.DateTimeField(verbose_name="Data do evento")
    local = models.CharField(max_length=150, verbose_name="Endereço")
    description = models.TextField(verbose_name="Descrição")
    spots = models.PositiveIntegerField(verbose_name="Vagas")
    duration = models.PositiveIntegerField(verbose_name="Duração")
    slug = models.SlugField(max_length=100, blank=True, unique=True)

    organizers = models.ManyToManyField(
        Organization, related_name="events", verbose_name="Organizadores"
    )
    participants = models.ManyToManyField(
        Volunteer, related_name="events", verbose_name="Participantes"
    )

    @property
    def remaining_spots(self):
        return self.spots - Subscription.objects.filter(event=self).count()

    class Meta:
        ordering = ["title"]
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"

    def save(self, *args, **kwargs):
        new_slug = slugify(self.title)

        if self.slug != new_slug:
            self.slug = new_slug

        return super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("event:event_details", args=[self.slug])
