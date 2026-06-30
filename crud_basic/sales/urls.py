from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [
    # Redirect root to dashboard
    path('', lambda request: redirect('dashboard'), name='root_redirect'),
    
    # Auth urls
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard urls
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # CRUD urls
    path('sales/', views.sale_list, name='sale_list'),
    path('sales/create/', views.sale_create, name='sale_create'),
    path('sales/<int:pk>/update/', views.sale_update, name='sale_update'),
    path('sales/<int:pk>/delete/', views.sale_delete, name='sale_delete'),
]
