# pacientes/urls.py
from django.urls import path
from . import views

app_name = 'pacientes'

urlpatterns = [
    # listado_pacientes llama a la vista def listado_pacientes
    path('', views.listado_pacientes, name='listado_pacientes'),
    
    # detalle_paciente llama a la vista def detalle_paciente
    path('<int:pk>/perfil/', views.detalle_paciente, name='detalle_paciente'), # Usé 'perfil' para ser más específico
]