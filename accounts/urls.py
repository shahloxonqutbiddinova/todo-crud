from django.urls import path
from .views import LoginAuthView, LogoutAuthView, RegisterAuthView
from . import views


urlpatterns = [
    path('', views.start_view, name='start-page'),
    path("login/", LoginAuthView.as_view(), name = 'login'),
    path("logout/", LogoutAuthView.as_view(), name = 'logout'),
    path("register/", RegisterAuthView.as_view(), name = 'register'),
]