from django.urls import path
from apps.organization import views

app_name = "event"

urlpatterns = [
    path("list/", views.EventList.as_view(), name="list_events"),
    path("list/my", views.EventList.as_view(), name="list_my_events"),
    path("create/", views.EventSave.as_view(), name="create_event"),
    path("<slug:slug>/delete/", views.EventDelete.as_view(), name="delete_event"),
    path("<slug:slug>/edit/", views.EventSave.as_view(), name="edit_event"),
    path("<slug:slug>/details/", views.EventDetails.as_view(), name="event_details"),
]
