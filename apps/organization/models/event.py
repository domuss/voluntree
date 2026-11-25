from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify

from apps.organization.models import Organization
from apps.volunteer.models import Subscription, Volunteer


class EventQuerySet(models.QuerySet):
    def with_participant_count(self):
        return self.annotate(_participants_count=models.Count("subscriptions", distinct=True))

    def active(self, active=True):
        # Equivalente SQL de Event.is_active, antes de aplicar paginação.
        queryset = self.with_participant_count()
        condition = models.Q(
            canceled=False, event_date__gt=timezone.now(),
            spots__gt=models.F("_participants_count"),
        )
        return queryset.filter(condition) if active else queryset.exclude(condition)


class Event(models.Model):
    objects = EventQuerySet.as_manager()

    title = models.CharField(max_length=100, verbose_name="Título", unique=True)
    event_date = models.DateTimeField(verbose_name="Data do evento")
    local = models.CharField(max_length=150, verbose_name="Endereço")
    description = models.TextField(verbose_name="Descrição")
    spots = models.PositiveIntegerField(verbose_name="Vagas")
    duration = models.PositiveIntegerField(verbose_name="Duração")
    slug = models.SlugField(max_length=100, blank=True, unique=True)
    check_in_activated = models.BooleanField(default=False)
    canceled = models.BooleanField(default=False, db_default=False)

    organizers = models.ManyToManyField(
        Organization, related_name="events", verbose_name="Organizadores", blank=True
    )

    @property
    def remaining_spots(self):
        count = getattr(self, "_participants_count", None)
        if count is None:
            count = Subscription.objects.filter(event=self).count()
        return self.spots - count

    @property
    def has_started(self):
        return self.event_date is not None and self.event_date <= timezone.now()

    @property
    def is_active(self):
        return (
            self.event_date is not None
            and not self.canceled
            and not self.has_started
            and self.remaining_spots > 0
        )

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
