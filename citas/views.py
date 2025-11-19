from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.contrib import messages
from datetime import datetime, date
from django.db.models import Q 


from usuarios.models import Paciente 
from .forms import CitaForm
from .models import Cita
from django.http import JsonResponse
from datetime import timedelta
from django.utils import timezone 




def agenda(request):
    """Muestra la lista de citas próximas."""
    
    hoy = timezone.now()
    
    
    if request.user.is_authenticated:
        try:
            paciente = Paciente.objects.get(perfil__user=request.user)
            citas_proximas = Cita.objects.filter(
                paciente=paciente,
                fecha_hora_inicio__gte=hoy
            ).order_by('fecha_hora_inicio')
        except Paciente.DoesNotExist:
            citas_proximas = Cita.objects.none() 
    else:
        citas_proximas = Cita.objects.none()

    context = {
        'citas': citas_proximas,
        'hoy': hoy,
    }
    return render(request, 'citas_agenda.html', context)

def detalle_cita(request, pk):
    """Muestra el detalle de una cita específica."""
    cita = get_object_or_404(Cita, pk=pk)
    
    if not request.user.is_superuser and cita.paciente.perfil.user != request.user:
         messages.error(request, "Acceso denegado: Esta no es su cita.")
         return redirect(reverse('citas:agenda'))
         
    return render(request, 'detalle.html', {'cita': cita})

def cancelar_cita(request, pk):
    """Permite cambiar el estado de una cita a CANCELADA."""
    cita = get_object_or_404(Cita, pk=pk)
    
    
    if not request.user.is_superuser and cita.paciente.perfil.user != request.user:
         messages.error(request, "Acceso denegado: No puede cancelar esta cita.")
         return redirect(reverse('citas:agenda'))
         
    if request.method == 'POST':
        cita.estado = Cita.ESTADO_CANCELADA 
        cita.save()
        messages.success(request, "Cita cancelada con éxito.")
        return redirect(reverse('citas:agenda')) 
    
    return render(request, 'citas/cancelada.html', {'cita': cita})



def confirmacion_cita(request, cita_id):
    """
    Muestra los detalles de la cita agendada para la confirmación.
    """
    cita = get_object_or_404(Cita, pk=cita_id)
    
    
    if not request.user.is_superuser and cita.paciente.perfil.user != request.user:
         messages.error(request, "Acceso denegado a la confirmación.")
         return redirect(reverse('citas:agenda'))
         
    context = {
        'cita': cita
    }
    return render(request, 'confirmacion.html', context)



class NuevaCitaView(LoginRequiredMixin, View):
    """
    Maneja la presentación y el procesamiento del formulario de Cita.
    Redirige a la confirmación tras el éxito.
    """
    
    template_name = 'nueva.html'
    
    def get(self, request):
        """Muestra el formulario vacío."""
        form = CitaForm()
        context = {
            'form': form,
            'titulo': 'Agendar Nueva Cita'
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        """Procesa el envío del formulario."""
        form = CitaForm(request.POST)
        
        if form.is_valid():
            try:
                
                paciente = Paciente.objects.get(perfil__user=request.user)
                
                
                cita = form.save(commit=False)
                cita.paciente = paciente
                
                
                cita.save()
                
                
                return redirect(reverse('citas:cita_confirmada', kwargs={'cita_id': cita.pk}))
                
            except Paciente.DoesNotExist:
                messages.error(request, "Error de perfil. Solo los usuarios con perfil de Paciente pueden agendar citas.")
                
                return redirect(reverse('citas:agenda')) 
            except Exception as e:
                messages.error(request, f"Error inesperado al guardar la cita: {e}")
                
        
        context = {
            'form': form,
            'titulo': 'Agendar Nueva Cita (Error)'
        }
        return render(request, self.template_name, context)


HORA_INICIO_JORNADA = 9 
HORA_FIN_JORNADA = 18 
DURACION_CITA = 60 

def obtener_horarios_disponibles(request):
    """
    Retorna una lista JSON de las horas libres para un kinesiólogo y fecha dados.
    """
    kinesiologo_id = request.GET.get('kinesiologo_id')
    fecha_str = request.GET.get('fecha')

    if not kinesiologo_id or not fecha_str:
        return JsonResponse({'error': 'Faltan parámetros de Kinesiólogo o Fecha.'}, status=400)

    try:
        from datetime import datetime 
        
        fecha_obj = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        
        
        inicio_dia = timezone.make_aware(datetime.combine(fecha_obj, datetime.min.time().replace(hour=HORA_INICIO_JORNADA)))
        fin_dia = timezone.make_aware(datetime.combine(fecha_obj, datetime.min.time().replace(hour=HORA_FIN_JORNADA)))
        
        
        citas_agendadas = Cita.objects.filter(
            kinesiologo_id=kinesiologo_id,
            fecha_hora_inicio__date=fecha_obj
        ).values_list('fecha_hora_inicio', 'duracion_minutos')
        
        
        horarios_posibles = []
        hora_actual = inicio_dia
        
        while hora_actual < fin_dia:
            es_disponible = True
            
            for cita_inicio, duracion in citas_agendadas:
                cita_fin = cita_inicio + timedelta(minutes=duracion)
                

                if hora_actual < cita_fin and (hora_actual + timedelta(minutes=DURACION_CITA)) > cita_inicio:
                    es_disponible = False
                    break
            
            
            if es_disponible and (hora_actual + timedelta(minutes=DURACION_CITA)) <= fin_dia:
                horarios_posibles.append({
                    'hora': hora_actual.strftime('%H:%M'),
                    'valor': hora_actual.isoformat(), 
                })
            
            hora_actual += timedelta(minutes=DURACION_CITA)
            
        return JsonResponse({'horarios': horarios_posibles})

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)