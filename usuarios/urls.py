# usuarios/urls.py

from django.urls import path
from . import views
from .views import RegistroPacienteView

app_name = 'usuarios'

urlpatterns = [
    # 🚨 NUEVO ORDEN: La ruta 'login/' debe apuntar a la vista de autenticación 🚨
    # Cuando se llama con 'path('login/', include('usuarios.urls'))' desde el proyecto,
    # el path vacío se convierte en '/login/', ejecutando esta vista.
    path('', views.autenticar_paciente, name='autenticar_paciente'),
    path('registro/', RegistroPacienteView.as_view(), name='registro_paciente'),

    # La ruta de inicio real debe tener un nombre de ruta explícito (ej: 'inicio/')
    path('inicio/', views.inicio_usuarios, name='inicio'),
]