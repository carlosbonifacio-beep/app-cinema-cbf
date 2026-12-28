from django.contrib import admin
from django.urls import path, include
from cartelera import views as cartelera_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cartelera/', include('cartelera.urls')),

    # Ejercicio 1
    path('peliculas/por-duracion/', cartelera_views.peliculas_por_duracion, name='peliculas_por_duracion'),

    # Ejercicio 2
    path('cine/estadisticas/', cartelera_views.cine_estadisticas, name='cine_estadisticas'),

    # Ejercicio 3
    path('funciones/economicas/', cartelera_views.funciones_economicas, name='funciones_economicas'),
    path('funciones/premium/', cartelera_views.funciones_premium, name='funciones_premium'),
    path('funciones/nodisponibles-/', cartelera_views.funciones_no_disponibles, name='funciones_no_disponibles'),
]