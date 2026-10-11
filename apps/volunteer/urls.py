from django.urls import path
from .views import Subscribe, Unsubscribe, MySubscriptions

app_name = "volunteer"

urlpatterns = [
    path("<slug:slug>/subscribe", Subscribe.as_view(), name = "subscribe"),
    path("<slug:slug>/unsubscribe", Unsubscribe.as_view(), name = "unsubscribe"),
    path("mySubscriptions", MySubscriptions.as_view(), name = "mySubscriptions")
]