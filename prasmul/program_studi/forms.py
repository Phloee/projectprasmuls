from django import forms
from .models import PilihanProgram

class PilihProgramForm(forms.ModelForm):
    class Meta:
        model = PilihanProgram
        fields = ['program', 'jurusan_pertama', 'kampus_pertama', 'jurusan_kedua', 'kampus_kedua']