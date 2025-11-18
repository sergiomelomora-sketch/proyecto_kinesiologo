# pacientes/admin.py

from django.contrib import admin
#  Cambia la importación a la app donde está el modelo Paciente 
from usuarios.models import Paciente # Asumiendo que está en la app 'usuarios'

# Registra el modelo
admin.site.register(Paciente)
