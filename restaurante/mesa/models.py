from django.db import models

# Create your models here.
class Mesa(models.Model):
    nro_mesa = models.PositiveIntegerField()
    nro_asientos = models.PositiveIntegerField()
    esta_llena = models.BooleanField(default=False)
    def __str__(self):
            return f"{self.nro_mesa}, Ocupada={self.esta_llena}"