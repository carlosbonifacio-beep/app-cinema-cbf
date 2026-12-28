from django.db import models
from programacion.models import Funcion

class Entrada(models.Model):
    funcion = models.ForeignKey(Funcion, on_delete=models.CASCADE)
    asiento = models.CharField(max_length=10)
    vendido = models.BooleanField(default=False)

    def __str__(self):
        estado = "Vendida" if self.vendido else "Disponible"
        return f"Asiento {self.asiento} - {self.funcion.pelicula.titulo} ({estado})"

class SnackCompra(models.Model):
    entrada = models.ForeignKey(Entrada, on_delete=models.CASCADE)
    producto = models.CharField(max_length=100)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.producto} x{self.cantidad} (Asiento {self.entrada.asiento})"