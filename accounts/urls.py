from django.urls import path
from . import views

from django.contrib.auth import views as auth_views
from .forms import MduiAuthenticationForm

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register, name='register'),
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html',
            authentication_form=MduiAuthenticationForm,
            redirect_authenticated_user=True
        ),
        name='login'
    ),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='/accounts/login'),
        name='logout'
    ),
    path('profile/', views.profile, name='profile'),
]