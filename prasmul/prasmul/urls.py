from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('mahasiswa.urls')),
    path('program/', include('program_studi.urls')),
]
