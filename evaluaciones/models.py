# evaluaciones/models.py
from django.db import models
from usuarios.models import Paciente 
from citas.models import Cita # Opcional: Relacionar la evaluación con una cita específica

class Evaluacion(models.Model):
    """Modelo para registrar la evaluación de un paciente."""
    
    paciente = models.ForeignKey(Paciente, on_delete=models.PROTECT, related_name='evaluaciones')
    
    # Podrías relacionarlo con la cita donde se realizó (HU04 de tu documentación)
    cita = models.OneToOneField(Cita, on_delete=models.SET_NULL, null=True, blank=True)
    
    fecha_evaluacion = models.DateTimeField(auto_now_add=True)
    
    # Contenido de la evaluación
    diagnostico = models.TextField()
    plan_tratamiento = models.TextField()
    progreso_observado = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Evaluación de {self.paciente} del {self.fecha_evaluacion.strftime('%Y-%m-%d')}"