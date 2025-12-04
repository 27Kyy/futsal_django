from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Standing, Match, Team

from .forms import TeamRegistrationForm
from django.contrib import messages # Untuk notifikasi berhasil
from django.shortcuts import redirect
from django.db.models import Q

def klasemen_view(request):
    # Ambil semua data klasemen, urutkan sesuai setting di models (Poin tertinggi)
    data_klasemen = Standing.objects.all()
    
    context = {
        'klasemen_list': data_klasemen
    }
    return render(request, 'competitions/klasemen.html', context)

def klasemen_view(request):
    # Kita siapkan dictionary untuk menampung data per grup
    list_grup = ['A', 'B', 'C', 'D']
    data_per_grup = []

    for g in list_grup:
        # Ambil standing dimana tim-nya tergabung dalam grup 'g'
        # Filter: team__group (artinya masuk ke relasi team, cek field group)
        klasemen = Standing.objects.filter(team__group=g).order_by('-points', '-goal_difference', '-goals_for')
        
        # Masukkan ke list jika ada datanya
        data_per_grup.append({
            'nama_grup': g,
            'data': klasemen
        })
    
    context = {
        'data_per_grup': data_per_grup
    }
    return render(request, 'competitions/klasemen.html', context)

# --- Tambahkan fungsi baru ini ---
def jadwal_view(request):
    query = request.GET.get('q') # Ambil kata kunci dari kotak pencarian
    
    upcoming_matches = Match.objects.filter(status__in=['pending', 'live']).order_by('match_time')
    completed_matches = Match.objects.filter(status='finished').order_by('-match_time')

    # Jika ada pencarian, filter hasilnya
    if query:
        # Cari dimana nama Home Team mengandung query ATAU (|) nama Away Team mengandung query
        upcoming_matches = upcoming_matches.filter(
            Q(home_team__name__icontains=query) | Q(away_team__name__icontains=query)
        )
        completed_matches = completed_matches.filter(
            Q(home_team__name__icontains=query) | Q(away_team__name__icontains=query)
        )

    context = {
        'upcoming': upcoming_matches,
        'completed': completed_matches,
        'query': query # Kirim balik kata kuncinya agar tidak hilang dari kotak input
    }
    return render(request, 'competitions/jadwal.html', context)

# 1. View untuk menampilkan Halaman Detail (HTML)
def match_detail(request, match_id):
    match = get_object_or_404(Match, pk=match_id)
    return render(request, 'competitions/match_detail.html', {'match': match})

# 2. View untuk API Data Skor (JSON) - Dipanggil oleh JavaScript
def match_data_api(request, match_id):
    try:
        match = Match.objects.get(pk=match_id)
        data = {
            'home_score': match.home_score,
            'away_score': match.away_score,
            'status': match.status,
            'status_display': match.get_status_display(), # Mengambil teks 'Sedang Berlangsung' dll
        }
        return JsonResponse(data)
    except Match.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)
    
# --- View Pendaftaran Tim ---
def daftar_tim(request):
    # 1. Cek Kuota Dulu
    JUMLAH_KUOTA = 32
    jumlah_tim_sekarang = Team.objects.count()

    # Jika kuota penuh, jangan tampilkan form, tapi tampilkan pesan 'Penuh'
    if jumlah_tim_sekarang >= JUMLAH_KUOTA:
        return render(request, 'competitions/penuh.html') 

    # 2. Logika Pendaftaran Biasa
    if request.method == 'POST':
        form = TeamRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pendaftaran berhasil! Tim Anda sudah terdaftar.')
            return redirect('home')
    else:
        form = TeamRegistrationForm()

    return render(request, 'competitions/daftar.html', {'form': form})