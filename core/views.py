from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')

def peraturan(request):
    return render(request, 'core/peraturan.html')