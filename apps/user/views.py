from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.views import LoginView, LogoutView


class LoginChoiceView(TemplateView):
    template_name = "user/login.html"


class VolunteerLoginView(LoginView):
    template_name = "user/login_volunteer.html"
    redirect_authenticated_user = True


class OrganizationLoginView(LoginView):
    template_name = "user/login_organization.html"
    redirect_authenticated_user = True


class MyLogoutView(LogoutView):
    next_page = "login"
