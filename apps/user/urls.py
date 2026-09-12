from django.urls import path
from .views import LoginChoiceView, VolunteerLoginView, OrganizationLoginView, MyLogoutView

urlpatterns = [
    path("login/", LoginChoiceView.as_view(), name="login"),
    path("login/voluntario/", VolunteerLoginView.as_view(), name="login_volunteer"),
    path("login/ong/", OrganizationLoginView.as_view(), name="login_organization"),
    path("logout/", MyLogoutView.as_view(), name="logout"),
]