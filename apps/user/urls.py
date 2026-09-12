from django.urls import path
from .views import MyLoginView, MyLogoutView, volunteer_signup, organization_signup

urlpatterns = [
    path("login/", MyLoginView.as_view(), name="login"),
    path("logout/", MyLogoutView.as_view(), name="logout"),
    path("signup/voluntario/", volunteer_signup, name="signup_volunteer"),
    path("signup/ong/", organization_signup, name="signup_organization"),
]