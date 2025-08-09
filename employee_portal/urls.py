from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('notes/', include('notes.urls')),
    path('leave/', include('leave.urls')),

    # Auth
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Fallback: if something redirects to /accounts/login/, send to /login/
    path('accounts/login/', lambda request: redirect('/login/', permanent=False)),

    # Homepage → send to /notes/
    path('', lambda request: redirect('/notes/')),
]
