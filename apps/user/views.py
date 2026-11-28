from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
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
