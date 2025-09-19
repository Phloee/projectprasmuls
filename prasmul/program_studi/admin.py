from django.contrib import admin
from .models import PilihanProgram

@admin.register(PilihanProgram)
class PilihanProgramAdmin(admin.ModelAdmin):
    list_display = (
        'mahasiswa', 
        'program', 
        'jurusan_pertama', 
        'kampus_pertama', 
        'jurusan_kedua', 
        'kampus_kedua', 
        'submitted_at'
    )
    list_filter = ('program', 'submitted_at')  # filter berdasarkan program atau tanggal submit
    search_fields = (
        'mahasiswa__email', 
        'jurusan_pertama', 
        'kampus_pertama', 
        'jurusan_kedua', 
        'kampus_kedua'
    )
    ordering = ('-submitted_at',)