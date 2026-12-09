from django.contrib import admin
from .models import Horario


@admin.register(Horario)
class HorarioAdmin(admin.ModelAdmin):
    list_display = ('id', 'materia', 'maestro', 'grupo', 'horario', 'fecha_creacion')
    search_fields = ('materia', 'maestro', 'grupo')
