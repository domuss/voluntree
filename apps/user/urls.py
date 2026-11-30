from django.urls import path
from django.views.decorators.cache import never_cache

from apps.organization.views import OrganizationPixRemove, OrganizationPixSave

from .views import (
    MyLoginView,
    MyLogoutView,
    OrganizationSignupView,
    ProfileView,
    VolunteerSignupView,
    follow_account,
    unfollow_account,
    OwnProfileView,
    ProfileEditView,
    ConnectionListView,
)

app_name = "user"

urlpatterns = [
    path("me/", never_cache(OwnProfileView.as_view()), name="my_profile"),
    path("me/edit/", never_cache(ProfileEditView.as_view()), name="edit_profile"),
    path("me/following/", never_cache(ConnectionListView.as_view()), name="my_following"),
    path("me/followers/", never_cache(ConnectionListView.as_view(direction="followers")), name="my_followers"),
    path("<int:pk>/following/", never_cache(ConnectionListView.as_view()), name="following"),
    path("<int:pk>/followers/", never_cache(ConnectionListView.as_view(direction="followers")), name="followers"),
    path("<int:pk>/", never_cache(ProfileView.as_view()), name="profile"),
    path("<int:pk>/follow/", follow_account, name="follow"),
    path("<int:pk>/unfollow/", unfollow_account, name="unfollow"),
    path("<int:pk>/pix/", OrganizationPixSave.as_view(), name="manage_pix"),
    path("<int:pk>/pix/remove/", OrganizationPixRemove.as_view(), name="remove_pix"),
    path("login/", MyLoginView.as_view(), name="login"),
    path("logout/", MyLogoutView.as_view(), name="logout"),
    path("signup/voluntario/", VolunteerSignupView.as_view(), name="signup_volunteer"),
    path("signup/ong/", OrganizationSignupView.as_view(), name="signup_organization"),
]
