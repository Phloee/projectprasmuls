from django.urls import path
from . import views

app_name = 'program_studi'

urlpatterns = [
    path('pilih/', views.pilih_program, name='pilih_program'),
]