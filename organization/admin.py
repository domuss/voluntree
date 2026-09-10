from django.contrib import admin

from organization.models import Organization, Event

# Register your models here.
admin.site.register(Organization)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    filter_horizontal = ("organizers", "participants")

