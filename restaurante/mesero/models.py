from django.db import models

# Create your models here.
class Mesero(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=50)
    edad = models.PositiveIntegerField()
    def __str__(self):
        return self.nombre