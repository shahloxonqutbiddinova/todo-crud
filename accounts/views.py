from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm



def start_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    return redirect('login')


class LoginAuthView(LoginView):
    template_name = 'login.html'
    success_url = reverse_lazy('index')

class LogoutAuthView(LogoutView):
    template_name = 'logout.html'

class RegisterAuthView(CreateView):
    template_name = 'register.html'
    form_class = UserCreationForm
    fields = ['username', 'password', 'email']
    success_url = reverse_lazy('login')
