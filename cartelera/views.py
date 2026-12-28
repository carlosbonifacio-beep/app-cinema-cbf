from django.db.models import Avg, Min, Max, Sum
from django.shortcuts import render
from .models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra

def lista_cartelera(request):
    peliculas = Pelicula.objects.all().order_by('titulo')
    return render(request, 'cartelera/lista_cartelera.html', {'peliculas': peliculas})

# Ejercicio 1: Películas por duración
def peliculas_por_duracion(request):
    cortas = Pelicula.objects.filter(duracion__lt=90).order_by('duracion')
    medias = Pelicula.objects.filter(duracion__gte=90, duracion__lte=120).order_by('duracion')
    largas = Pelicula.objects.filter(duracion__gt=120).order_by('duracion')

    context = {
        'cortas': cortas,
        'medias': medias,
        'largas': largas,
        'total_cortas': cortas.count(),
        'total_medias': medias.count(),
        'total_largas': largas.count(),
    }
    return render(request, 'cartelera/peliculas_por_duracion.html', context)

# Ejercicio 2: Estadísticas del cine
def cine_estadisticas(request):
    stats_peliculas = Pelicula.objects.aggregate(
        duracion_promedio=Avg('duracion'),
        duracion_minima=Min('duracion'),
        duracion_maxima=Max('duracion'),
    )
    stats_funciones = Funcion.objects.aggregate(
        precio_promedio=Avg('precio'),
    )
    stats_snacks = SnackCompra.objects.aggregate(
        total_unidades=Sum('cantidad'),
    )

    context = {
        'total_peliculas': Pelicula.objects.count(),
        'duracion_promedio': stats_peliculas['duracion_promedio'] or 0,
        'duracion_minima': stats_peliculas['duracion_minima'] or 0,
        'duracion_maxima': stats_peliculas['duracion_maxima'] or 0,
        'total_funciones': Funcion.objects.count(),
        'precio_promedio': stats_funciones['precio_promedio'] or 0,
        'total_entradas': Entrada.objects.count(),
        'total_snacks': stats_snacks['total_unidades'] or 0,
    }
    return render(request, 'cartelera/cine_estadisticas.html', context)

# Ejercicio 3: Clasificación de funciones
def funciones_economicas(request):
    funciones = Funcion.objects.filter(precio__lte=15, estado='activa').order_by('precio')
    return render(request, 'cartelera/funciones_list.html', {
        'titulo': 'Funciones Económicas (≤ S/ 15 - Activas)',
        'funciones': funciones,
        'total': funciones.count(),
    })

def funciones_premium(request):
    funciones = Funcion.objects.filter(precio__gt=15, estado='activa').order_by('-precio')
    return render(request, 'cartelera/funciones_list.html', {
        'titulo': 'Funciones Premium (> S/ 15 - Activas)',
        'funciones': funciones,
        'total': funciones.count(),
    })

def funciones_no_disponibles(request):
    funciones = Funcion.objects.exclude(estado='activa')
    return render(request, 'cartelera/funciones_list.html', {
        'titulo': 'Funciones No Disponibles',
        'funciones': funciones,
        'total': funciones.count(),
    })