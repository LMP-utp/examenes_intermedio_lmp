from django.db import models
from comensal.models import Comensal
from mesero.models import Mesero
from plato.models import Plato
from mesa.models import Mesa

# Create your models here.
class Pedido(models.Model):
    fecha = models.DateField()
    comensal = models.ForeignKey(Comensal, on_delete=models.CASCADE)
    mesero = models.ForeignKey(Mesero, on_delete=models.CASCADE)
    plato = models.ForeignKey(Plato, on_delete=models.CASCADE)
    mesa = models.ForeignKey(Mesa, on_delete=models.CASCADE)
    def __str__(self):
            return f"{self.plato.nombre} para la mesa {self.mesa.nro_mesa}"