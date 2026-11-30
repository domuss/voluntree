from datetime import date
from typing import Any

from django.contrib import messages
from django.conf import settings
from django.db import models, transaction
from django.db.models import Count, Q
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.utils.text import slugify
from django.views import View
from django.views.generic.detail import DetailView
from django.views.generic.edit import DeleteView, FormView, UpdateView
from django.views.generic.list import ListView
from django.contrib.auth.mixins import LoginRequiredMixin

from apps.organization.exports import participants_csv, participants_xlsx
from apps.organization.forms import CheckInForm, EventForm, OrganizationPixForm
from apps.organization.mixins import (
    OrganizationRequiredMixin,
    OwnOrganizationProfileRequiredMixin,
)
from apps.organization.models import organization
from apps.organization.models.event import Event
from apps.organization.models.organization import Organization
from apps.organization.models.pix import OrganizationPix
from apps.volunteer.models.subscription import Subscription
from apps.volunteer.models.volunteer import Volunteer
from apps.core.listing import LoadingErrorMixin, SafePaginationMixin, NameOrderingMixin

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
        form = EventForm(instance=event, curr_org=request.user.organization)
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


class EventCancel(OrganizationRequiredMixin, View):
    def get(self, request, slug):
        event = _get_event_from_org(request.user.organization, slug)
        return render(
            request, "organization/event/confirm_cancel.html", {"event": event}
        )

    def post(self, request, slug):
        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(),
                slug=slug,
                organizers=request.user.organization,
            )
            if event.canceled:
                messages.info(request, "Este evento já está cancelado.")
            else:
                event.canceled = True
                event.save(update_fields=["canceled"])
                messages.success(request, "Evento cancelado com sucesso.")
        return redirect(event)


class EventDetails(DetailView):
    model = Event
    template_name = "organization/event/details.html"

    # o que carregar, evita de deixar lazy e fazer várias queries
    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .with_participant_count()
            .prefetch_related(
                models.Prefetch(
                    "organizers",
                    queryset=Organization.objects.select_related("user").order_by(
                        "user__name", "pk"
                    ),
                )
            )
        )

    # colocar variáveis no template
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["now"] = timezone.now()
        context["participants_count"] = self.object._participants_count
        volunteer = getattr(self.request.user, "volunteer", None)
        subscription = (
            Subscription.objects.filter(event=self.object, volunteer=volunteer).first()
            if volunteer is not None
            else None
        )
        context["volunteer_subscription"] = subscription
        context["is_subscribe"] = subscription is not None
        context["is_interested"] = (
            volunteer is not None
            and self.object.interests.filter(volunteer=volunteer).exists()
        )
        context["available_spots"] = self.object.remaining_spots
        context["event_is_active"] = self.object.is_active
        context["event_has_finished"] = self.object.has_started
        context["is_organizer"] = (
            getattr(self.request.user, "organization", None)
            and self.request.user.organization in self.object.organizers.all()
        )

        return context


class EventPeopleListMixin(LoadingErrorMixin, SafePaginationMixin, NameOrderingMixin):
    name_field = "user__name"

    def get_paginate_by(self, queryset):
        return settings.EVENT_PEOPLE_PAGE_SIZE

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["event"] = self.event
        return context


class EventVolunteerList(OrganizationRequiredMixin, EventPeopleListMixin, ListView):
    template_name = "organization/event/volunteer_list.html"
    context_object_name = "volunteers"

    def get_queryset(self):
        self.event = _get_event_from_org(
            self.request.user.organization, self.kwargs["slug"]
        )
        return (
            Volunteer.objects.filter(subscriptions__event=self.event)
            .select_related("user")
            .distinct()
            .order_by(*self.get_name_ordering())
        )


class EventOrganizerList(LoginRequiredMixin, EventPeopleListMixin, ListView):
    # Os organizadores já são visíveis nos detalhes do evento para contas autenticadas.
    template_name = "organization/event/organizer_list.html"
    context_object_name = "organizers"

    def get_queryset(self):
        self.event = get_object_or_404(Event, slug=self.kwargs["slug"])
        return self.event.organizers.select_related("user").distinct().order_by(
            *self.get_name_ordering()
        )


class EventParticipantsMixin:
    def get_attendance_filter(self):
        attendance = self.request.GET.get("attendance", "all")
        return (
            attendance
            if attendance in {"all", "checked_in", "not_checked_in"}
            else "all"
        )

    def get_queryset(self):
        self.event = _get_event_from_org(
            self.request.user.organization, self.kwargs["slug"]
        )
        self.subscriptions = Subscription.objects.filter(event=self.event)
        subscriptions = self.subscriptions
        self.attendance = self.get_attendance_filter()
        if self.attendance != "all":
            subscriptions = subscriptions.filter(
                showed_up_at__isnull=self.attendance == "not_checked_in"
            )
        return subscriptions.select_related("volunteer__user__organization").order_by(
            "volunteer__user__name", "pk"
        )


class EventAttendanceList(EventParticipantsMixin, OrganizationRequiredMixin, ListView):
    template_name = "organization/event/checkin_list.html"
    context_object_name = "subscriptions"
    paginate_by = 8

    def get_attendance_filter(self):
        if not self.event.check_in_activated:
            return "all"
        return super().get_attendance_filter()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A consulta base preserva os totais globais, sem filtro ou paginação.
        totals = self.subscriptions.aggregate(
            registered=Count("pk"),
            checked_in=Count("pk", filter=Q(showed_up_at__isnull=False)),
            not_checked_in=Count("pk", filter=Q(showed_up_at__isnull=True)),
        )
        context.update(event=self.event, totals=totals, attendance=self.attendance)
        participant_query = self.request.GET.copy()
        if self.event.check_in_activated:
            participant_query["attendance"] = self.attendance
        else:
            participant_query.pop("attendance", None)
        context["participant_query"] = participant_query
        return context


class EventParticipantsExport(EventParticipantsMixin, OrganizationRequiredMixin, View):
    export_format = "csv"

    def get(self, request, *args, **kwargs):
        subscriptions = self.get_queryset()
        export = participants_xlsx if self.export_format == "xlsx" else participants_csv
        return export(self.event, subscriptions.iterator(chunk_size=2000))


class EventList(ListView):
    model = Event
    template_name = "organization/event/list.html"
    paginate_by = 4
    order_by_fields = ["title", "event_date", "spots", "duration"]

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        context["my"] = "/my" in self.request.path
        return context

    def get_queryset(self):
        filters = self.__get_filters()
        ordering = self.__get_ordering()
        search = self.__get_search()

        queryset = Event.objects.filter(search, **filters)
        if "/my" in self.request.path:
            queryset = queryset.filter(organizers__user=self.request.user)
        open_events = self.request.GET.get("open", "").upper()
        if open_events in {"TRUE", "FALSE"}:
            queryset = queryset.active(open_events == "TRUE")
        else:
            queryset = queryset.with_participant_count()
        return queryset.order_by(ordering)

    def __get_ordering(self):
        params = self.request.GET
        order_by = params.get("order_by")
        order = params.get("order")
        default = "title"

        if not order_by:
            return default

        if not order:
            order = ""

        if (order_by := order_by.lower()) in self.order_by_fields:
            return f"{order}{order_by}"

        return default

    def __get_filters(self):
        filters = {}
        filters.update(self.__get_duration_filter())
        filters.update(self.__get_date_filter())

        return filters

    def __get_search(self):
        params = self.request.GET
        search = params.get("q")

        if search is None:
            return Q()

        return Q(title__unaccent__icontains=search) | Q(
            description__unaccent__icontains=search
        )

    def __get_date_filter(self):
        params = self.request.GET
        event_date_e = params.get("event_date_e")
        event_date_lte = params.get("event_date_lte")
        event_date_gte = params.get("event_date_gte")

        if event_date_e is not None:
            event_date_e = date.fromisoformat(event_date_e)
            return {"event_date__date": event_date_e}

        if event_date_gte is not None:
            event_date_gte = date.fromisoformat(event_date_gte)
            return {"event_date__date__gte": event_date_gte}

        if event_date_lte is not None:
            event_date_lte = date.fromisoformat(event_date_lte)
            return {"event_date__date__lte": event_date_lte}

        return {}

    def __get_duration_filter(self):
        params = self.request.GET
        duration_lte = params.get("duration_lte")
        duration_gte = params.get("duration_gte")

        if duration_gte is not None:
            return {"duration__gte": int(duration_gte)}

        if duration_lte is not None:
            return {"duration__lte": int(duration_lte)}

        return {}


class EventCheckInList(OrganizationRequiredMixin, View):
    def get(self, request, event_slug):
        event = _get_event_from_org(request.user.organization, event_slug)
        url = reverse("event:event_attendance", args=[event.slug])
        if request.GET:
            url = f"{url}?{request.GET.urlencode()}"
        return redirect(url)


class EventCheckIn(OrganizationRequiredMixin, UpdateView):
    form_class = CheckInForm
    template_name = "organization/event/checkin.html"

    def post(self, request, *args, **kwargs):
        with transaction.atomic():
            return super().post(request, *args, **kwargs)

    def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        self.object = self.get_object()

        if self.object.showed_up_at != None:
            messages.info(self.request, "Usuário já credenciado!")
            return redirect("event:event_attendance", slug=self.kwargs["event_slug"])

        return super().get(request, *args, **kwargs)

    def get_success_url(self) -> str:
        messages.info(self.request, "Usuário credenciado!")
        return reverse("event:event_attendance", args=[self.kwargs["event_slug"]])

    def form_valid(self, form):
        form.instance.showed_up_at = timezone.now()
        return super().form_valid(form)

    def get_object(self, queryset=...):
        if hasattr(self, "object") and self.object is not None:
            return self.object

        events = Event.objects.all()
        if self.request.method == "POST":
            events = events.select_for_update()
        event = get_object_or_404(
            events,
            slug=self.kwargs["event_slug"],
            organizers__user=self.request.user,
            check_in_activated=True,
            canceled=False,
        )
        volunteer = get_object_or_404(Volunteer, pk=self.kwargs["volunteer_pk"])

        return Subscription.objects.get(event=event, volunteer=volunteer)

    def get_queryset(self):
        return Subscription.objects.filter(organizers__user=self.request.user)


class OrganizationPixSave(OwnOrganizationProfileRequiredMixin, FormView):
    form_class = OrganizationPixForm
    template_name = "organization/pix/form.html"
    http_method_names = ["get", "post", "head", "options"]

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["instance"] = getattr(self.request.user.organization, "pix_donation", None)
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["has_pix"] = context["form"].instance.pk is not None
        return context

    def form_valid(self, form):
        OrganizationPix.objects.update_or_create(
            organization=self.request.user.organization, defaults=form.cleaned_data
        )
        messages.success(self.request, "Dados Pix salvos.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("user:profile", kwargs={"pk": self.request.user.pk})


class OrganizationPixRemove(OwnOrganizationProfileRequiredMixin, View):
    def post(self, request, pk):
        OrganizationPix.objects.filter(organization=request.user.organization).delete()
        messages.success(request, "Dados Pix removidos.")
        return redirect("user:profile", pk=pk)
