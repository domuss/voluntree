from django.urls import path
from .views import MyLoginView, MyLogoutView, VolunteerSignupView, OrganizationSignupView
from .views import profile, follow_account

app_name = "user"

urlpatterns = [
    path("<int:pk>/", profile, name="profile"),
    path("<int:pk>/follow/", follow_account, name="follow"),
    path("login/", MyLoginView.as_view(), name="login"),
    path("logout/", MyLogoutView.as_view(), name="logout"),
    path("signup/voluntario/", VolunteerSignupView.as_view(), name="signup_volunteer"),
    path("signup/ong/", OrganizationSignupView.as_view(), name="signup_organization"),
]
