from django import forms
from .models import Mahasiswa

class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nama', 'npm', 'email', 'alamat', 'no_hp']  # tambahkan field
        widgets = {
            'nama': forms.TextInput(attrs={'placeholder': 'Nama lengkap'}),
            'npm': forms.TextInput(attrs={'placeholder': 'NPM'}),
            'email': forms.EmailInput(attrs={'placeholder': 'email@domain.com'}),
            'alamat': forms.Textarea(attrs={'rows':3, 'placeholder':'Alamat lengkap'}),
            'no_hp': forms.TextInput(attrs={'placeholder':'08xx-xxxx-xxxx'}),
        }
