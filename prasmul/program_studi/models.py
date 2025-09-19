from django.db import models
from django.conf import settings

# Create your models here.

class PilihanProgram(models.Model):
    mahasiswa = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    program = models.CharField(max_length=20)  # misal: S1, S1 Extend, S2, S3
    jurusan_pertama = models.CharField(max_length=100)
    kampus_pertama = models.CharField(max_length=100)
    jurusan_kedua = models.CharField(max_length=100)
    kampus_kedua = models.CharField(max_length=100)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.mahasiswa.email} - {self.program}"