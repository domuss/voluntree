from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.cache import never_cache
from django.views.generic.list import ListView
from django.http import HttpRequest, HttpResponseBadRequest, JsonResponse
from django.http.response import Http404
from django.db import transaction
from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404, render
from django.contrib.auth.mixins import UserPassesTestMixin

from apps.organization.views import _get_event
from apps.volunteer.models import EventInterest, Subscription
from apps.organization.models import Event
from apps.volunteer.mixins import VolunteerRequiredMixin


class Subscribe(VolunteerRequiredMixin, View):

    def post(self, request: HttpRequest, slug: str):
        volunteer = request.user.volunteer

        with transaction.atomic():
            event: Event | Http404 = get_object_or_404(
                Event.objects.select_for_update().filter(slug=slug)
            )

            is_subscribe: bool = Subscription.objects.filter(
                volunteer=volunteer, event=event
            ).exists()

            if is_subscribe:
                messages.info(request, "Você já está escrito nesse evento!")
            elif not event.is_active:
                if event.canceled:
                    messages.error(request, "Este evento está cancelado.")
                elif event.has_started:
                    messages.error(request, "As inscrições deste evento estão encerradas.")
                else:
                    messages.error(request, "Não há mais vagas disponíveis!")
            else:
                Subscription.objects.create(event=event, volunteer=volunteer)
                messages.success(request, "Inscrição realizada!")

        return redirect("event:event_details", slug=slug)


class Unsubscribe(VolunteerRequiredMixin, View):

    def post(self, request: HttpRequest, slug: str):
        volunteer = request.user.volunteer

        with transaction.atomic():
            event = _get_event(slug=slug)

            unsub: tuple[int, dict] = Subscription.objects.filter(
                volunteer=volunteer, event=event
            ).delete()

            if unsub[0] == 0:
                messages.error(request, "Você não está inscrito neste evento.")
            else:
                messages.success(request, "Desinscrição realizada com sucesso!")

        return redirect("volunteer:mySubscriptions")


class MySubscriptions(VolunteerRequiredMixin, ListView):
    model = Subscription
    paginate_by = 10
    context_object_name = "MySubscriptions"
    template_name = "volunteer/mySubscriptions.html"

    def get_queryset(self):
        return Subscription.objects.filter(
            volunteer=self.request.user.volunteer
        ).select_related("event")


@method_decorator(never_cache, name="dispatch")
class GenerateQRCode(VolunteerRequiredMixin, View):
    def get(self, request, event_slug: str):
        subscription = Subscription.objects.select_related("event").filter(
            event__slug=event_slug, volunteer=request.user.volunteer
        ).first()
        if subscription is None or not subscription.can_generate_qr_code:
            return render(request, "volunteer/qrcode_unavailable.html", status=404)

        return render(
            request,
            "volunteer/qrcode.html",
            {
                "link": reverse(
                    "event:check_in", args=[subscription.event.slug, subscription.volunteer_id]
                ),
                "event_title": subscription.event.title,
            },
        )


class SetEventInterest(VolunteerRequiredMixin, View):
    def post(self, request, slug):
        action = request.POST.get("action")
        if action not in {"mark", "remove"}:
            return HttpResponseBadRequest("Ação de interesse inválida.")
        with transaction.atomic():
            event = get_object_or_404(Event.objects.select_for_update(), slug=slug)
            interests = EventInterest.objects.filter(volunteer=request.user.volunteer, event=event)
            if action == "mark":
                EventInterest.objects.get_or_create(volunteer=request.user.volunteer, event=event)
            else:
                interests.delete()
        if "application/json" in request.headers.get("Accept", ""):
            return JsonResponse({"interested": action == "mark"})
        messages.success(request, "Interesse marcado." if action == "mark" else "Interesse removido.")
        if request.POST.get("source") == "interests":
            return redirect("volunteer:my_interests")
        return redirect("event:event_details", slug=event.slug)


class MyInterests(VolunteerRequiredMixin, ListView):
    model = EventInterest
    template_name = "volunteer/my_interests.html"
    context_object_name = "interests"
    paginate_by = 10

    def get_queryset(self):
        return EventInterest.objects.filter(volunteer=self.request.user.volunteer).select_related("event")
