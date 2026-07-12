from django import forms
from .models import Kapal, Penumpang, PesananTiket, RuteJadwal

class KapalForm(forms.ModelForm):
    class Meta:
        model = Kapal
        fields = '__all__'
        widgets = {
            'nama_kapal': forms.TextInput(attrs={'class': 'form-control'}),
            'kapasitas_penumpang': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class RuteJadwalForm(forms.ModelForm):
    class Meta:
        model = RuteJadwal
        fields = '__all__'
        widgets = {
            'kapal': forms.Select(attrs={'class': 'form-control'}),
            'pelabuhan_asal': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Bau-Bau, Sulawesi Tenggara'}),
            'pelabuhan_tujuan': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tual, Maluku Tenggara'}),
        }

class PenumpangForm(forms.ModelForm):
    class Meta:
        model = Penumpang
        fields = '__all__'
        widgets = {
            'nik': forms.TextInput(attrs={'class': 'form-control'}),
            'nama_lengkap': forms.TextInput(attrs={'class': 'form-control'}),
        }

class PesananTiketForm(forms.ModelForm):
    class Meta:
        model = PesananTiket
        fields = ['kode_booking', 'rute_jadwal'] # Sebutkan field-nya secara jelas
        widgets = {
            'kode_booking': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: PL-001'}),
            'rute_jadwal': forms.Select(attrs={'class': 'form-control'}), # Ini akan memunculkan dropdown rute
        }