from django.shortcuts import render


def index(request):
    return render(request, 'gallery/index.html')


def artist(request):
    return render(request, 'gallery/artist.html')
