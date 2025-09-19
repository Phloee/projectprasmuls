from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Mahasiswa
from .forms import MahasiswaRegisterForm  # import form jika mau dipakai

class MahasiswaAdmin(UserAdmin):
    add_form = MahasiswaRegisterForm  # form ini akan dipakai saat tambah user di admin
    model = Mahasiswa
    list_display = ('email', 'first_name', 'last_name', 'tanggal_lahir', 'asal_sma', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('email',)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Informasi Personal', {'fields': ('first_name', 'middle_name', 'last_name', 'tanggal_lahir', 'asal_sma')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'middle_name', 'last_name', 'tanggal_lahir', 'asal_sma', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )

admin.site.register(Mahasiswa, MahasiswaAdmin)