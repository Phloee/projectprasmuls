from django.shortcuts import render, redirect
from .forms import PilihProgramForm
from .models import PilihanProgram
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def pilih_program(request):
    pilihan = None

    if request.method == "POST":
        form = PilihProgramForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.mahasiswa = request.user
            obj.save()
            # simpan data pilihan untuk modal
            pilihan = {
                'program': obj.program,
                'jurusan_pertama': obj.jurusan_pertama,
                'kampus_pertama': obj.kampus_pertama,
                'jurusan_kedua': obj.jurusan_kedua,
                'kampus_kedua': obj.kampus_kedua,
            }
    else:
        form = PilihProgramForm()
        form.fields['program'].initial = 'S1'

    return render(request, 'program_studi/pilih_program.html', {'form': form, 'pilihan': pilihan})