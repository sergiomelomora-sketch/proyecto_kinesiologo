# evaluaciones/urls.py
from django.urls import path
from . import views

app_name = 'evaluaciones'

urlpatterns = [
    # 1. Ver todas las evaluaciones (o por paciente)
    path('', views.listado_evaluaciones, name='listado_evaluaciones_general'),
    
    # 2. Ver evaluaciones filtradas por paciente
    path('paciente/<int:paciente_pk>/', views.listado_evaluaciones, name='listado_evaluaciones_paciente'),
    
    # 3. Crear nueva evaluación para un paciente
    path('paciente/<int:paciente_pk>/nueva/', views.nueva_evaluacion, name='nueva_evaluacion'),
]