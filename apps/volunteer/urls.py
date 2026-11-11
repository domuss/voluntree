from django.urls import path
from .views import GenerateQRCode, Subscribe, Unsubscribe, MySubscriptions, MyInterests, SetEventInterest

app_name = "volunteer"

urlpatterns = [
    path("interests/", MyInterests.as_view(), name="my_interests"),
    path("<slug:slug>/interest/", SetEventInterest.as_view(), name="set_interest"),
    path("<slug:slug>/subscribe", Subscribe.as_view(), name="subscribe"),
    path("<slug:slug>/unsubscribe", Unsubscribe.as_view(), name="unsubscribe"),
    path("mySubscriptions", MySubscriptions.as_view(), name="mySubscriptions"),
    path("<slug:event_slug>/qrcode", GenerateQRCode.as_view(), name="qrcode"),
]
