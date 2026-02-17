from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('calculate-tax/', views.calculate_tax, name='calculate_tax'),
    path('calculate-gst/', views.calculate_gst, name='calculate_gst'),
    path('estimate-tds/', views.estimate_tds, name='estimate_tds'),
]
