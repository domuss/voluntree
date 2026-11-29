from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.detail import DetailView
from django.views.decorators.http import require_POST
from allauth.account.views import LoginView, LogoutView, SignupView
from .forms import VolunteerSignUpForm, OrganizationSignUpForm
from .models import Follow, User


class MyLoginView(LoginView):
    template_name = "user/login.html"


class MyLogoutView(LogoutView):
    pass


class ProfileSignupView(SignupView):
    profile_kind = None

    def get_form_class(self):
        return self.form_class

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["profile_kind"] = self.profile_kind
        self.request.session["signup_profile_type"] = self.profile_kind
        return context


class VolunteerSignupView(ProfileSignupView):
    template_name = "user/signup_volunteer.html"
    form_class = VolunteerSignUpForm
    profile_kind = "volunteer"


class OrganizationSignupView(ProfileSignupView):
    template_name = "user/signup_organization.html"
    form_class = OrganizationSignUpForm
    profile_kind = "organization"

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Organização cadastrada com sucesso!")
        return response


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
