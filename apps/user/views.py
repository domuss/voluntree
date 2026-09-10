from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView


class MyLoginView(LoginView):
    template_name = "user/login.html"
    redirect_authenticated_user = True 


class MyLogoutView(LogoutView):
    next_page = "login"
