from django import forms
from .models import Team

class TeamRegistrationForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'group', 'contact_person', 'phone_number', 'logo'] # Tambah 'group'
        
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Tim'}),
            'group': forms.Select(attrs={'class': 'form-select'}), # Dropdown pilihan
            'contact_person': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'logo': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'name': 'Nama Tim',
            'group': 'Pilih Grup',
            'contact_person': 'Penanggung Jawab',
            'phone_number': 'Nomor WA/HP',
            'logo': 'Logo Tim (Opsional)',
        }