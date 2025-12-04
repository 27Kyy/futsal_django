from django.urls import path
from . import views

urlpatterns = [
    path('klasemen/', views.klasemen_view, name='klasemen'),
    path('jadwal/', views.jadwal_view, name='jadwal'),
    # URL Halaman Detail (contoh: /kompetisi/match/1/)
    path('match/<int:match_id>/', views.match_detail, name='match_detail'),
    
    # URL API (contoh: /kompetisi/api/match/1/)
    path('api/match/<int:match_id>/', views.match_data_api, name='match_data_api'),

    path('daftar/', views.daftar_tim, name='daftar_tim'),
]