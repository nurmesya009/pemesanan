from django.http import HttpResponse
from django.shortcuts import render, redirect 
from pelni.forms import PenumpangForm, KapalForm, PesananTiketForm, RuteJadwalForm
from pelni.models import DetailTiket 

# 1. LAMAN PEMESAN TIKET
def laman_pemesan(request):
    if request.method == 'POST':
        penumpang_form = PenumpangForm(request.POST)
        pesanan_form = PesananTiketForm(request.POST)
        
        if penumpang_form.is_valid() and pesanan_form.is_valid():
            
            penumpang = penumpang_form.save()
            
            pesanan = pesanan_form.save(commit=False)
            pesanan.user = request.user 
            pesanan.save()
            
            DetailTiket.objects.create(pesanan=pesanan, penumpang=penumpang)
            return redirect('laman_pemesan')
    else:
        penumpang_form = PenumpangForm()
        pesanan_form = PesananTiketForm()

    return render(request, 'pemesan.html', {
        'penumpang_form': penumpang_form,
        'pesanan_form': pesanan_form
    })

# 2. LAMAN PENJAGA LOKET
def laman_loket(request):
    semua_tiket = DetailTiket.objects.all().select_related('pesanan', 'penumpang')
    return render(request, 'penjaga_loket.html', {'semua_tiket': semua_tiket})

# 3. LAMAN ADMIN PELNI
def laman_admin(request):
    kapal_form = KapalForm()
    rute_form = RuteJadwalForm()

    if request.method == 'POST':
        if 'submit_kapal' in request.POST:
            kapal_form = KapalForm(request.POST)
            if kapal_form.is_valid():
                kapal_form.save()
                return redirect('laman_admin')
        
        elif 'submit_rute' in request.POST:
            rute_form = RuteJadwalForm(request.POST)
            if rute_form.is_valid():
                rute_form.save()
                return redirect('laman_admin')
            else:
                # KUNCI DETEKSI: Lihat terminal cmd tempat Anda runserver setelah klik submit
                print("=== ERROR FORM RUTE ===")
                print(rute_form.errors)
                print("=======================")

    return render(request, 'admin_pelni.html', {
        'kapal_form': kapal_form,
        'rute_form': rute_form
    })