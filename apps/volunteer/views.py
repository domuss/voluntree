from django.views import View
from django.http import HttpRequest
from apps.organization.views import _get_event
from django.db import transaction
from django.contrib import messages
from django.shortcuts import redirect
from apps.user.models import User


class Subscribe(View):
    def post(self, request: HttpRequest, slug: str):
        volunteer = request.user.volunteer

        with transaction.atomic():
            event = _get_event(slug=slug)
        
            if event.participants.filter(pk=volunteer.pk):
                messages.info(request, "Você já está escrito nesse evento!")
            elif event.participants.count() >= event.spots:
                messages.error(request, "Não há mais vagas disponíveis!")
            else:
                event.participants.add(volunteer)
                messages.success(request, "Inscrição realizada!")

        return redirect("event:event_details", slug=slug)


class Unsubscribe(View):

    def post(self, request: HttpRequest, slug: str):
        volunteer = request.user.volunteer

        with transaction.atomic():
            event = _get_event(slug=slug)

            if volunteer in event.participants.all():
                event.participants.remove(volunteer)
                messages.success(request, "Desinscrição realizada com succeso !")
            else:
                messages.error(request, "Você não está escrito(a) nesse evento !")

        return redirect("event:event_details", slug=slug)
                