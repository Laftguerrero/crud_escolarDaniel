from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Horario


class HorarioForm(forms.ModelForm):
    class Meta:
        model = Horario
        fields = ['materia', 'maestro', 'grupo', 'horario']
        labels = {
            'materia': 'Materia',
            'maestro': 'Maestro',
            'grupo': 'Grupo',
            'horario': 'Horario (ej. Lunes 8:00 - 10:00)',
        }


class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Correo electrónico')

    class Meta:
        model = User
        fields = ['username', 'email']
