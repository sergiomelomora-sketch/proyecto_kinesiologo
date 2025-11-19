# citas/urls.py

from django.urls import path
from . import views
from usuarios.views import index

 
app_name = 'citas' 

urlpatterns = [
 
    path('agenda/', views.agenda, name='agenda'), 
    

    path('agendar/', views.NuevaCitaView.as_view(), name='agendar_cita'), 
    
    path('detalle/<int:pk>/', views.detalle_cita, name='detalle_cita'),
    path('cancelar/<int:pk>/', views.cancelar_cita, name='cancelar_cita'),
    
    
    path('api/horarios/', views.obtener_horarios_disponibles, name='api_horarios'),
    
    
    path('confirmacion/<int:cita_id>/', views.confirmacion_cita, name='cita_confirmada'),
    path('dashboard/', index, name='dashboard'),
    
]