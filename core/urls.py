from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Path kosong artinya halaman utama
    path('peraturan/', views.peraturan, name='peraturan'),
]