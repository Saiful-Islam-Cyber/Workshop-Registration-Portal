from django.urls import path
from . import views

app_name = 'workshops'

urlpatterns = [
    path('', views.workshop_catalog, name='catalog'),
    path('workshops/<int:pk>/', views.workshop_detail, name='detail'),
    path('register/', views.register_workshop, name='register'),
    path('register/success/<str:registration_id>/', views.register_success, name='register_success'),
    path('registration-status/', views.registration_status, name='status_check'),
]
