from django import forms
from .models import Mahasiswa
from django.contrib.auth import authenticate

class MahasiswaRegisterForm(forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)

    class Meta:
        model = Mahasiswa
        fields = ['email', 'first_name', 'middle_name', 'last_name', 'tanggal_lahir', 'asal_sma']
        widgets = {
            'tanggal_lahir': forms.DateInput(attrs={'type': 'date'})
        }

    def clean_password2(self):
        p1 = self.cleaned_data.get("password1")
        p2 = self.cleaned_data.get("password2")
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Password dan konfirmasi password tidak sama")
        return p2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user

class MahasiswaLoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if email and password:
            user = authenticate(email=email, password=password)
            if not user:
                raise forms.ValidationError("Email atau password salah")
            cleaned_data["user"] = user
        return cleaned_data