from django.urls import path
from . import views

app_name = 'mahasiswa'

urlpatterns = [
    path('', views.home, name='home'), 
    path('daftar/', views.daftar_mahasiswa, name='daftar_mahasiswa'),
    path('login/', views.mahasiswa_login, name='login'),
    path('logout/', views.mahasiswa_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'), 
]