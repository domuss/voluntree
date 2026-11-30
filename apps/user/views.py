from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.detail import DetailView
from django.views.decorators.http import require_POST
from allauth.account.views import LoginView, LogoutView, SignupView
from .forms import VolunteerSignUpForm, OrganizationSignUpForm
from .models import Follow, User
from django.db import DatabaseError, transaction
from django.views.generic import ListView, UpdateView
from apps.core.listing import LoadingErrorMixin, SafePaginationMixin, NameOrderingMixin
from django.http import JsonResponse
from django.urls import reverse
from urllib.parse import urlencode
from .connections import connected_accounts, connection_totals
from .profile_forms import ProfileEditForm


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


class ProfileView(LoginRequiredMixin, LoadingErrorMixin, DetailView):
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
        context.update(connection_totals(self.object))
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


class OwnProfileView(ProfileView):
    def get_object(self, queryset=None):
        return get_object_or_404(self.get_queryset(), pk=self.request.user.pk)


class ProfileEditView(LoginRequiredMixin, LoadingErrorMixin, UpdateView):
    form_class = ProfileEditForm
    template_name = "user/profile_edit.html"

    def get_object(self, queryset=None):
        return get_object_or_404(User, pk=self.request.user.pk, is_active=True)

    def form_valid(self, form):
        try:
            with transaction.atomic():
                self.object = form.save()
        except DatabaseError:
            form.add_error(None, "Não foi possível salvar. Confira os dados e tente novamente.")
            return self.form_invalid(form)
        messages.success(self.request, "Perfil atualizado com sucesso.")
        if self.request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({"redirect_url": reverse("user:my_profile")})
        return redirect("user:my_profile")


class ConnectionListView(LoginRequiredMixin, LoadingErrorMixin, SafePaginationMixin, NameOrderingMixin, ListView):
    template_name = "user/connections.html"
    context_object_name = "accounts"
    paginate_by = 12
    direction = "following"

    def get_queryset(self):
        self.account = get_object_or_404(
            User, pk=self.kwargs.get("pk", self.request.user.pk), is_active=True
        )
        self.query = self.request.GET.get("q", "").strip()
        return connected_accounts(self.account, self.direction).filter(
            name__icontains=self.query
        ).order_by(*self.get_name_ordering())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(connection_totals(self.account))
        context.update(account=self.account, direction=self.direction, query=self.query)
        return context


@login_required
@require_POST
def unfollow_account(request, pk):
    account = get_object_or_404(User, pk=pk)
    # Não aceita uma identidade de seguidor diferente da sessão.
    for field in ("follower", "follower_id", "user_id"):
        if field in request.POST and request.POST[field] != str(request.user.pk):
            return JsonResponse({"error": "Você só pode remover seus próprios vínculos."}, status=403)
    if account.pk == request.user.pk:
        return JsonResponse({"error": "Você não pode deixar de seguir a própria conta."}, status=400)
    if request.POST.get("source") == "following":
        query = {key: request.POST[key] for key in ("q", "order", "page") if key in request.POST}
        destination = reverse("user:my_following") + "?" + urlencode(query)
    else:
        destination = reverse("user:profile", args=[pk])
    try:
        with transaction.atomic():
            Follow.objects.filter(follower=request.user, followed=account).delete()
    except DatabaseError:
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({"error": "A remoção não foi confirmada. Tente novamente."}, status=503)
        messages.error(request, "A remoção não foi confirmada. Tente novamente.")
        return redirect(destination)
    messages.success(request, "Você não segue mais esta conta.")
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse({"redirect_url": destination})
    return redirect(destination)
