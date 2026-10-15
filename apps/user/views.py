from django.shortcuts import render, redirect
from django.contrib.auth.views import login_not_required
from django.utils.decorators import method_decorator
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login
from django.db import transaction
from .forms import VolunteerSignUpForm, OrganizationSignUpForm
from .models import User
from apps.volunteer.models import Volunteer
from apps.organization.models import Organization
from django.views.generic.edit import FormView
from django.urls import reverse_lazy
from .mixins import AnonymousRequiredMixin


# @method_decorator(login_not_required, name="dispatch")
@method_decorator(login_not_required, name="dispatch")
class MyLoginView(LoginView):
    template_name = "user/login.html"
    redirect_authenticated_user = True


class MyLogoutView(LogoutView):
    next_page = "user:login"


@method_decorator(login_not_required, name="dispatch")
class VolunteerSignupView(AnonymousRequiredMixin, FormView):
    template_name = "user/signup_volunteer.html"
    form_class = VolunteerSignUpForm
    success_url = reverse_lazy("core:home")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)


@method_decorator(login_not_required, name="dispatch")
class OrganizationSignupView(AnonymousRequiredMixin, FormView):
    template_name = "user/signup_organization.html"
    form_class = OrganizationSignUpForm
    success_url = reverse_lazy("core:home")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)
