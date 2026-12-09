from django.db import models


class Horario(models.Model):
    materia = models.CharField(max_length=100)
    maestro = models.CharField(max_length=100)
    grupo = models.CharField(max_length=50)
    horario = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.materia} - {self.maestro} ({self.grupo})"
