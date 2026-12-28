from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from cartelera.views import (
    PeliculaListCreateAPIView,
    PeliculaRetrieveUpdateDestroyAPIView,
    EntradaListCreateAPIView,
    SnackCompraListAPIView,
    PeliculasTopVendidasAPIView,
)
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

    # Reforzamiento 04 - JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Reforzamiento 04 - APIs REST (DRF)
    path('api/peliculas/', PeliculaListCreateAPIView.as_view(), name='api_pelicula_list_create'),
    path('api/peliculas/top-vendidas/', PeliculasTopVendidasAPIView.as_view(), name='api_peliculas_top_vendidas'),
    path('api/peliculas/<int:pk>/', PeliculaRetrieveUpdateDestroyAPIView.as_view(), name='api_pelicula_detail'),
    path('api/entradas/', EntradaListCreateAPIView.as_view(), name='api_entrada_list_create'),
    path('api/snacks/', SnackCompraListAPIView.as_view(), name='api_snack_list'),
]