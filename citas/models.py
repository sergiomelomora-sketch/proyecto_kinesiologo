# citas/models.py

from django.db import models
from usuarios.models import Kinesiologo, Paciente 

# Opciones de estado para la cita
ESTADO_AGENDADA = 'AG'
ESTADO_CONFIRMADA = 'CF'
ESTADO_CANCELADA = 'CL'
ESTADO_FINALIZADA = 'FN'
ESTADO_CHOICES = (
    (ESTADO_AGENDADA, 'Agendada'),
    (ESTADO_CONFIRMADA, 'Confirmada'),
    (ESTADO_CANCELADA, 'Cancelada'),
    (ESTADO_FINALIZADA, 'Finalizada'),
)

class Cita(models.Model):
    """Modelo para representar una cita médica."""
    
    # Llaves foráneas a los modelos de otras apps
    kinesiologo = models.ForeignKey(Kinesiologo, on_delete=models.PROTECT, related_name='citas_atendidas')
    paciente = models.ForeignKey(Paciente, on_delete=models.PROTECT, related_name='citas_solicitadas')
    
    # Campos de la cita
    fecha_hora_inicio = models.DateTimeField() 
    duracion_minutos = models.PositiveSmallIntegerField(default=60) 
    motivo = models.TextField(blank=True, null=True)
    
    # Estado de la cita (para las HU03 y HU04)
    estado = models.CharField(
        max_length=2,
        choices=ESTADO_CHOICES,
        default=ESTADO_AGENDADA
    )
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('kinesiologo', 'fecha_hora_inicio') 
        ordering = ['fecha_hora_inicio']

    def __str__(self):
        return f"Cita de {self.paciente} con {self.kinesiologo} el {self.fecha_hora_inicio.strftime('%d-%m-%Y %H:%M')}"
