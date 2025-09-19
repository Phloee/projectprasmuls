from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django import forms
from .models import Mahasiswa
from .forms import MahasiswaRegisterForm, MahasiswaLoginForm
from program_studi.models import PilihanProgram

# Create your views here.

# Form pendaftaran mahasiswa
class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['email', 'first_name', 'middle_name', 'last_name', 'tanggal_lahir', 'asal_sma']

def home(request):
    return render(request, "mahasiswa/home.html")

def daftar_mahasiswa(request):
    if request.method == "POST":
        form = MahasiswaRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mahasiswa:login')  # atau halaman login
    else:
        form = MahasiswaRegisterForm()
    return render(request, 'mahasiswa/daftar.html', {'form': form})

def mahasiswa_login(request):
    if request.method == "POST":
        form = MahasiswaLoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data.get("user")
            login(request, user)  # login user
            return redirect("mahasiswa:dashboard")  # arahkan ke halaman dashboard setelah login
    else:
        form = MahasiswaLoginForm()
    return render(request, "mahasiswa/login.html", {"form": form})

def mahasiswa_logout(request):
    logout(request)
    return redirect("mahasiswa:login")

@login_required
def dashboard(request):
    try:
        pilihan = PilihanProgram.objects.get(mahasiswa=request.user)
    except PilihanProgram.DoesNotExist:
        pilihan = None

    return render(request, "mahasiswa/dashboard.html", {
        "user": request.user,
        "pilihan": pilihan
    })