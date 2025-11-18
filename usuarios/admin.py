# usuarios/admin.py

from django.contrib import admin
# Asumimos que Perfil y Kinesiologo están en el mismo models.py
from .models import Perfil, Kinesiologo 

# Registra ambos modelos para que aparezcan en el Admin
admin.site.register(Perfil)
admin.site.register(Kinesiologo)