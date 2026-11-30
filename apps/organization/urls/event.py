from django.urls import path
from apps.organization import views

app_name = "event"

urlpatterns = [
    path("list/", views.EventList.as_view(), name="list_events"),
    path("list/my", views.EventList.as_view(), name="list_my_events"),
    path("create/", views.EventSave.as_view(), name="create_event"),
    path("<slug:slug>/delete/", views.EventDelete.as_view(), name="delete_event"),
    path("<slug:slug>/cancel/", views.EventCancel.as_view(), name="cancel_event"),
    path("<slug:slug>/edit/", views.EventSave.as_view(), name="edit_event"),
    path("<slug:slug>/details/", views.EventDetails.as_view(), name="event_details"),
    path("<slug:slug>/volunteers/", views.EventVolunteerList.as_view(), name="event_volunteers"),
    path("<slug:slug>/organizers/", views.EventOrganizerList.as_view(), name="event_organizers"),
    path("<slug:slug>/attendance/", views.EventAttendanceList.as_view(), name="event_attendance"),
    path("<slug:slug>/attendance/export/", views.EventParticipantsExport.as_view(), name="export_participants"),
    path(
        "<slug:slug>/attendance/export/excel/",
        views.EventParticipantsExport.as_view(export_format="xlsx"),
        name="export_participants_excel",
    ),
    path(
        "<slug:event_slug>/checked-in/",
        views.EventCheckInList.as_view(),
        name="checked_in",
    ),
    path(
        "<slug:event_slug>/check-in/<int:volunteer_pk>",
        views.EventCheckIn.as_view(),
        name="check_in",
    ),
]
