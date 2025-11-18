# evaluaciones/views.py
from django.shortcuts import render, get_object_or_404
from .models import Evaluacion
from usuarios.models import Paciente

def listado_evaluaciones(request, paciente_pk=None):
    """Lista las evaluaciones, opcionalmente filtradas por paciente."""
    if paciente_pk:
        paciente = get_object_or_404(Paciente, pk=paciente_pk)
        evaluaciones = Evaluacion.objects.filter(paciente=paciente).order_by('-fecha_evaluacion')
    else:
        # Si no hay PK, lista todas (útil para el kinesiólogo)
        evaluaciones = Evaluacion.objects.all().order_by('-fecha_evaluacion')
    
    context = {'evaluaciones': evaluaciones, 'paciente': paciente if paciente_pk else None}
    
    # Apunta a la plantilla global evaluaciones_list.html
    return render(request, 'evaluaciones_list.html', context)

def nueva_evaluacion(request, paciente_pk):
    """Formulario para crear una nueva evaluación."""
    paciente = get_object_or_404(Paciente, pk=paciente_pk)
    # Lógica de formulario y POST iría aquí
    
    context = {'paciente': paciente}
    
    # Apunta a la plantilla global evaluaciones_encuesta.html
    return render(request, 'evaluaciones_encuesta.html', context)
