from django.db.models import Avg, Min, Max, Sum
from django.shortcuts import render
from .models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Count
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .serializers import (
    PeliculaSerializer,
    EntradaSerializer,
    SnackCompraSerializer,
    PeliculaTopVendidaSerializer,
)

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
# Reforzamiento 03 - Ejercicio 1: Listado y búsqueda de películas (CBV)
class PeliculaListView(ListView):
    model = Pelicula
    template_name = 'cartelera/pelicula_list.html'
    context_object_name = 'peliculas'

    def get_queryset(self):
        queryset = Pelicula.objects.all().order_by('titulo')
        q = self.request.GET.get('q', '').strip()
        if q:
            queryset = queryset.filter(titulo__icontains=q)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        context['total'] = context['peliculas'].count()
        return context


# Reforzamiento 03 - Ejercicio 2: Mantenimiento CRUD de películas (CBV)
class PeliculaDetailView(DetailView):
    model = Pelicula
    template_name = 'cartelera/pelicula_detail.html'
    context_object_name = 'pelicula'


class PeliculaCreateView(CreateView):
    model = Pelicula
    fields = '__all__'
    template_name = 'cartelera/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Registrar película'
        return context


class PeliculaUpdateView(UpdateView):
    model = Pelicula
    fields = '__all__'
    template_name = 'cartelera/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar película'
        return context


class PeliculaDeleteView(DeleteView):
    model = Pelicula
    template_name = 'cartelera/pelicula_confirm_delete.html'
    context_object_name = 'pelicula'
    success_url = reverse_lazy('pelicula_list')


# Reforzamiento 03 - Ejercicio 3: Clasificación de funciones (CBV)
class FuncionesEconomicasView(ListView):
    model = Funcion
    template_name = 'cartelera/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return Funcion.objects.filter(precio__lte=15, estado='activa').order_by('precio')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones Económicas (≤ S/ 15 - Activas)'
        context['total'] = context['funciones'].count()
        return context


class FuncionesPremiumView(ListView):
    model = Funcion
    template_name = 'cartelera/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return Funcion.objects.filter(precio__gt=15, estado='activa').order_by('-precio')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones Premium (> S/ 15 - Activas)'
        context['total'] = context['funciones'].count()
        return context


class FuncionesNoDisponiblesView(ListView):
    model = Funcion
    template_name = 'cartelera/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return Funcion.objects.exclude(estado='activa')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones No Disponibles'
        context['total'] = context['funciones'].count()
        return context

# Reforzamiento 04 - APIs REST con DRF y JWT

# a) Listado, búsqueda y creación de películas (/api/peliculas/)
class PeliculaListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = PeliculaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Pelicula.objects.all().order_by('titulo')
        search = self.request.query_params.get('search', '').strip()
        if search:
            queryset = queryset.filter(titulo__icontains=search)
        return queryset


# b) Detalle, actualización y eliminación de películas (/api/peliculas/<int:pk>/)
class PeliculaRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Pelicula.objects.all()
    serializer_class = PeliculaSerializer
    permission_classes = [IsAuthenticated]


# c) Listado y creación de entradas (/api/entradas/)
class EntradaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Entrada.objects.all()
    serializer_class = EntradaSerializer
    permission_classes = [IsAuthenticated]


# Ejercicio 3: Búsqueda de compras de snacks (/api/snacks/)
class SnackCompraListAPIView(generics.ListAPIView):
    serializer_class = SnackCompraSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = SnackCompra.objects.all()
        search = self.request.query_params.get('search', '').strip()
        if search:
            queryset = queryset.filter(producto__icontains=search)
        return queryset


# Ejercicio 4: Películas más vendidas (/api/peliculas/top-vendidas/)
class PeliculasTopVendidasAPIView(generics.ListAPIView):
    serializer_class = PeliculaTopVendidaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Pelicula.objects.filter(funcion__entrada__vendido=True)
            .annotate(total_entradas_vendidas=Count('funcion__entrada'))
            .order_by('-total_entradas_vendidas')
        )