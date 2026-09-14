from django.urls import path
from apps.organization import views

app_name = "organization"

urlpatterns = [
    path("event/create/", views.EventSave.as_view(), name="create_event"),
    path("event/<slug:slug>/delete/", views.EventDelete.as_view(), name="delete_event"),
    path("event/<slug:slug>/edit/", views.EventSave.as_view(), name="edit_event"),
    path(
        "event/<slug:slug>/details/", views.EventDetails.as_view(), name="event_details"
    ),
]
