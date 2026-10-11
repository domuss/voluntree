from django.views import View
from django.http import HttpRequest
from django.http.response import Http404
from django.db import transaction
from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404

from apps.organization.views import _get_event
from apps.volunteer.models import Subscription
from apps.organization.models import Event


class Subscribe(View):

    def post(self, request: HttpRequest, slug: str):
        volunteer = request.user.volunteer

        with transaction.atomic():
            event: Event | Http404 = get_object_or_404(Event.objects.select_for_update().filter(slug=slug))
            
            is_subscribe: bool = Subscription.objects.filter(volunteer=volunteer, event=event).exists()

            spots: int = Subscription.objects.filter(event=event).count()
        
            if is_subscribe:
                messages.info(request, "Você já está escrito nesse evento!")
            elif spots >= event.spots:
                messages.error(request, "Não há mais vagas disponíveis!")
            else:
                Subscription.objects.create(event=event, volunteer=volunteer)
                messages.success(request, "Inscrição realizada!")

        return redirect("event:event_details", slug=slug)


class Unsubscribe(View):

    def post(self, request: HttpRequest, slug: str):
        volunteer = request.user.volunteer

        with transaction.atomic():
            event = _get_event(slug=slug)

            unsub:tuple[int, dict] = Subscription.objects.filter(volunteer=volunteer, event=event).delete()

            if unsub[0] == 0:
                messages.error(request, "Você não está escrito(a) nesse evento !")
            else:
                messages.success(request, "Desinscrição realizada com succeso !")

        return redirect("event:event_details", slug=slug)
                