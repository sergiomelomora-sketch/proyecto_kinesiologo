# citas/urls.py

from django.urls import path
from . import views

# Define el nombre de la aplicación 
app_name = 'citas' 

urlpatterns = [
    path('', views.agenda, name='agenda'),
    
    path('nueva/', views.NuevaCitaView.as_view(), name='nueva_cita'),
    
    path('detalle/<int:pk>/', views.detalle_cita, name='detalle_cita'),
    path('cancelar/<int:pk>/', views.cancelar_cita, name='cancelar_cita'),
    path('api/horarios/', views.obtener_horarios_disponibles, name='api_horarios'),
    
    #  CAMBIO CLAVE: Renombramos a 'cita_confirmada' 
    path('confirmacion/<int:cita_id>/', views.confirmacion_cita, name='cita_confirmada'),
    
]