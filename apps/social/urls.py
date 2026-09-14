from django.urls import path
from . import views

app_name = "social"

urlpatterns = [
    path("feed/", views.feed, name="feed"),
    path("post/<int:pk>/delete/", views.delete_post, name="delete_post"),
]
