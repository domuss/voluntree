from typing import cast

from django.http import HttpRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.utils import timezone
from django.utils.text import slugify
from django.views import View
from django.views.generic.detail import DetailView
from django.views.generic.edit import DeleteView
from django.views.generic.list import ListView
from django.contrib.auth.mixins import LoginRequiredMixin

from apps.organization.forms import EventForm
from apps.organization.mixins import OrganizationRequiredMixin
from apps.organization.models.event import Event
from apps.organization.models.organization import Organization
from apps.volunteer.models.subscription import Subscription

EVENT_FORM_TEMPLATE = "organization/event/form.html"


def _get_event(slug: str | None = None) -> Event | None:
    return get_object_or_404(Event, slug=slug) if slug is not None else None


def _get_event_from_org(
    organization: Organization, slug: str | None = None
) -> Event | None:
    return (
        get_object_or_404(Event, slug=slug, organizers=organization)
        if slug is not None
        else None
    )


class EventSave(OrganizationRequiredMixin, View):

    def get(self, request, slug: str | None = None):
        event = _get_event_from_org(request.user.organization, slug)
        form = EventForm(instance=event)
        page_title = f"{'Cadastro' if event is None else 'Alteração'} de evento"

        return render(
            request,
            EVENT_FORM_TEMPLATE,
            {"form": form, "page_title": page_title},
        )

    def post(self, request: HttpRequest, slug: str | None = None):
        event = _get_event_from_org(request.user.organization, slug)
        form = EventForm(request.POST, instance=event)
        page_title = f"{'Cadastro' if event is None else 'Alteração'} de evento"

        if not form.is_valid():
            return render(
                request,
                EVENT_FORM_TEMPLATE,
                {"form": form, "page_title": page_title},
            )

        event_saved = form.save()

        if event is None:
            event_saved.organizers.add(request.user.organization)

        if form.cleaned_data["create_more"]:
            return redirect("event:create_event")

        if form.cleaned_data["continue_editing"]:
            return redirect("event:edit_event", slug=event_saved.slug)

        return redirect(event_saved)


class EventDelete(OrganizationRequiredMixin, View):
    def get(self, request, slug: str | None = None):
        event: Event = get_object_or_404(
            Event, slug=slug, organizers__user=request.user
        )
        participants_count = event.subscriptions.count()

        return render(
            request,
            "organization/event/confirm_delete.html",
            {"event": event, "participants_count": participants_count},
        )

    def delete(self, request, slug: str | None = None):
        event: Event = get_object_or_404(
            Event, slug=slug, organizers__user=request.user
        )
        event.delete()

        return redirect("core:home")


class EventDetails(DetailView):
    model = Event
    template_name = "organization/event/details.html"

    # o que carregar, evita de deixar lazy e fazer várias queries
    def get_queryset(self):
        return super().get_queryset().prefetch_related("organizers__user")

    # colocar variáveis no template
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["now"] = timezone.now()
        context["participants_count"] = self.object.subscriptions.count()
        volunteer = getattr(self.request.user, "volunteer", None)
        context["is_subscribe"] = (
            volunteer is not None
            and Subscription.objects.filter(
                event=self.object, volunteer=volunteer
            ).exists()
        )
        context["available_spots"] = max(
            self.object.spots - context["participants_count"], 0
        )
        context["event_has_finished"] = self.object.event_date < context["now"]
        context["is_organizer"] = (
            getattr(self.request.user, "organization", None)
            and self.request.user.organization in self.object.organizers.all()
        )

        return context


class EventList(LoginRequiredMixin, ListView):
    model = Event
    template_name = "organization/event/list.html"
    paginate_by = 10

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        context["my"] = "/my" in self.request.path
        return context

    def get_queryset(self):
        if "/my" in self.request.path:
            return Event.objects.filter(organizers__user=self.request.user)

        return Event.objects.all()
