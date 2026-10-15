from django.urls import path
from django.views.generic.base import RedirectView
from . import views

app_name = "core"

urlpatterns = [
    # path('', views.home, name='home'),
    path("", RedirectView.as_view(pattern_name="event:list_events"), name="home"),
]
