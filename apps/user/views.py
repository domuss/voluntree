from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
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


@login_required
def profile(request, pk):
    account = get_object_or_404(User, pk=pk, is_active=True)
    return render(
        request,
        "user/profile.html",
        {
            "account": account,
            "is_following": Follow.objects.filter(
                follower=request.user, followed=account
            ).exists(),
        },
    )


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
