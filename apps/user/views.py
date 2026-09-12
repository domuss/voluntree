from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login
from django.db import transaction
from .forms import VolunteerSignUpForm, OrganizationSignUpForm
from .models import User
from apps.volunteer.models import Volunteer
from apps.organization.models import Organization


class MyLoginView(LoginView):
    template_name = "user/login.html"
    redirect_authenticated_user = True


class MyLogoutView(LogoutView):
    next_page = "login"


def volunteer_signup(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = VolunteerSignUpForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            with transaction.atomic():
                user = User.objects.create_user(
                    email=data["email"],
                    username=data["username"],
                    name=data["name"],
                    password=data["password1"],
                )
                Volunteer.objects.create(user=user, cpf=data["cpf"])
            login(request, user)
            return redirect("home")
    else:
        form = VolunteerSignUpForm()

    return render(request, "user/signup_volunteer.html", {"form": form})


def organization_signup(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
            form = OrganizationSignUpForm(request.POST)
            if form.is_valid():
                data = form.cleaned_data
                with transaction.atomic():
                    user = User.objects.create_user(
                        email=data["email"],
                        username=data["username"],
                        name=data["name"],
                        password=data["password1"],
                    )
                    Organization.objects.create(user=user, cnpj=data["cnpj"])
                login(request, user)
                return redirect("home")
    else:
        form = OrganizationSignUpForm()
    
    return render(request, "user/signup_organization.html", {"form": form})

