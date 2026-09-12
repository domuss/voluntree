from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView


class MyLoginView(LoginView):
    template_name = "user/login.html"
    redirect_authenticated_user = True


class MyLogoutView(LogoutView):
    next_page = "login"


def volunteer_signup(request):
    # TODO: casca por enquanto - falta validar e salvar o formulario (User + Volunteer)
    return render(request, "user/signup_volunteer.html")


def organization_signup(request):
    # TODO: casca por enquanto - falta validar e salvar o formulario (User + Organization)
    return render(request, "user/signup_organization.html")
