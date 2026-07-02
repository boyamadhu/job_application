from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='tracker/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    path('', views.dashboard_view, name='dashboard'),
    path('applications/', views.application_list_view, name='application_list'),
    path('applications/add/', views.application_create_view, name='application_create'),
    path('applications/<int:pk>/', views.application_detail_view, name='application_detail'),
    path('applications/<int:pk>/edit/', views.application_update_view, name='application_update'),
    path('applications/<int:pk>/delete/', views.application_delete_view, name='application_delete'),
]
