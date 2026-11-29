from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.cache import never_cache
from .models import Pelicula

@never_cache
@login_required
@permission_required('app_cartelera.add_pelicula', raise_exception=True)
def guardar_pelicula(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        imagen = request.FILES.get('imagen')
        Pelicula.objects.create(titulo=titulo, imagen=imagen)
        return redirect('ver_peliculas')

    return render(request, 'app_cartelera/guardar_pelicula.html')

@never_cache
@login_required
def ver_peliculas(request):
    peliculas = Pelicula.objects.all().order_by('-id')
    return render(request, 'app_cartelera/ver_peliculas.html', {'peliculas': peliculas})