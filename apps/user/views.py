from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.detail import DetailView
from django.views.decorators.http import require_POST
from django.contrib.auth.views import login_not_required
from django.utils.decorators import method_decorator
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login
from django.db import transaction
from .forms import VolunteerSignUpForm, OrganizationSignUpForm
from .models import Follow, User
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
        messages.success(self.request, "Organização cadastrada com sucesso!")
        return super().form_valid(form)


class ProfileView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "user/profile.html"
    context_object_name = "account"

    def get_queryset(self):
        return (
            super().get_queryset()
            .filter(is_active=True)
            .select_related("organization__pix_donation")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        organization = getattr(self.object, "organization", None)
        donation = getattr(organization, "pix_donation", None)
        context["is_following"] = Follow.objects.filter(
            follower=self.request.user, followed=self.object
        ).exists()
        context["can_manage_pix"] = (
            organization is not None and self.request.user.pk == self.object.pk
        )
        context["can_donate"] = donation is not None and donation.has_complete_data
        if context["can_donate"] and self.request.GET.get("doar") == "1":
            context["pix_donation"] = donation
        return context


@login_required
@require_POST
def follow_account(request, pk):
    account = get_object_or_404(User, pk=pk, is_active=True)
    if account.pk == request.user.pk:
        messages.error(request, "Você não pode seguir a própria conta.")
    else:
        Follow.objects.get_or_create(follower=request.user, followed=account)
        messages.success(request, "Você está seguindo esta conta.")
    return redirect("user:profile", pk=account.pk)
