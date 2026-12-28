from django.contrib import admin
from django.urls import path, include
from cartelera import views as cartelera_views
from cartelera.views import (
    lista_cartelera,
    peliculas_por_duracion,
    cine_estadisticas,
    PeliculaListView,
    PeliculaDetailView,
    PeliculaCreateView,
    PeliculaUpdateView,
    PeliculaDeleteView,
    FuncionesEconomicasView,
    FuncionesPremiumView,
    FuncionesNoDisponiblesView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cartelera/', include('cartelera.urls')),

    # Ejercicio 1
    path('peliculas/por-duracion/', cartelera_views.peliculas_por_duracion, name='peliculas_por_duracion'),

    # Ejercicio 2
    path('cine/estadisticas/', cartelera_views.cine_estadisticas, name='cine_estadisticas'),

    # Reforzamiento 03 - Películas (CRUD con CBV)
    path('peliculas/', PeliculaListView.as_view(), name='pelicula_list'),
    path('peliculas/crear/', PeliculaCreateView.as_view(), name='pelicula_create'),
    path('peliculas/<int:pk>/', PeliculaDetailView.as_view(), name='pelicula_detail'),
    path('peliculas/<int:pk>/editar/', PeliculaUpdateView.as_view(), name='pelicula_update'),
    path('peliculas/<int:pk>/eliminar/', PeliculaDeleteView.as_view(), name='pelicula_delete'),

    # Reforzamiento 03 - Funciones (CBV)
    path('funciones/economicas/', FuncionesEconomicasView.as_view(), name='funciones_economicas'),
    path('funciones/premium/', FuncionesPremiumView.as_view(), name='funciones_premium'),
    path('funciones/no-disponibles/', FuncionesNoDisponiblesView.as_view(), name='funciones_no_disponibles'),
]