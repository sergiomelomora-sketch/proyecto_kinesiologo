# evaluaciones/urls.py
from django.urls import path
from . import views

app_name = 'evaluaciones'

urlpatterns = [
    
    path('', views.listado_evaluaciones, name='listado_evaluaciones_general'),
    
    
    path('paciente/<int:paciente_pk>/', views.listado_evaluaciones, name='listado_evaluaciones_paciente'),
    
    
    path('paciente/<int:paciente_pk>/nueva/', views.nueva_evaluacion, name='nueva_evaluacion'),
]