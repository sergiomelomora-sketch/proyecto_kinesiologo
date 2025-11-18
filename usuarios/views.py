# usuarios/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login # Importamos la función login
from django.views.decorators.http import require_http_methods
from django.views import View # Necesario para la clase RegistroPacienteView
from django.urls import reverse # Necesario para redireccionar con nombres de URL
# 🚨 ¡IMPORTACIÓN FALLIDA ELIMINADA! Ya no intentamos importar make_random_password


# Importaciones de modelos y forms
from .models import Paciente, Perfil # Asegúrate de que Perfil también esté disponible
from citas.forms import RegistroPacienteForm # Importación del formulario
from django.contrib.auth import get_user_model

User = get_user_model()


def inicio_usuarios(request):
    return render(request, 'usuarios/inicio.html')


@require_http_methods(["GET", "POST"])
def autenticar_paciente(request):
    """
    Vista personalizada para autenticar usando RUT y los últimos 4 dígitos del celular.
    """
    if request.method == 'POST':
        rut = request.POST.get('rut')
        clave_celular = request.POST.get('clave_celular') # Los 4 dígitos
        
        if not rut or not clave_celular:
            messages.error(request, "Debe ingresar el RUT y la clave celular.")
            return render(request, 'usuarios_login.html', {'rut': rut, 'clave_celular': clave_celular})

        try:
            # 1. Buscar al paciente por el RUT (asumiendo que está en el modelo Paciente)
            paciente = Paciente.objects.get(rut=rut)
            
            # 2. Obtener los últimos 4 dígitos del número de teléfono del paciente
            telefono = paciente.telefono if paciente.telefono else ""
            ultimos_4_digitos = telefono[-4:] if len(telefono) >= 4 else ""
            
            # 3. Verificar si la clave ingresada coincide
            if clave_celular == ultimos_4_digitos:
                # 4. ¡Autenticación Exitosa! Iniciar sesión en Django
                # Nota: Esta autenticación asume que el usuario de Django tiene la contraseña de los 4 dígitos
                # hasheada correctamente, lo cual garantizamos en RegistroPacienteView.post
                login(request, paciente.perfil.user) 
                
                messages.success(request, f"Bienvenido/a, {paciente.nombre}.")
                return redirect('citas:agenda') # Redirigir al panel de citas
            else:
                messages.error(request, "RUT o clave celular incorrectos.")
                
        except Paciente.DoesNotExist:
            messages.error(request, "RUT no encontrado en el sistema. ¿Necesitas registrarte?")
        except AttributeError:
            messages.error(request, "Error de sistema: El paciente no tiene un usuario asociado.")
        except Exception as e:
            messages.error(request, f"Ocurrió un error inesperado. {e}")
            
        # Si la autenticación falla, renderiza el formulario con el error
        return render(request, 'usuarios_login.html', {'rut': rut, 'clave_celular': clave_celular})

    # Si es GET, simplemente muestra el formulario de login
    return render(request, 'usuarios_login.html')


# ----------------------------------------------------------------------
# VISTA DE REGISTRO DE PACIENTE (NUEVA)
# ----------------------------------------------------------------------

class RegistroPacienteView(View):
    template_name = 'usuarios_registro.html' # Asegúrate de crear este template

    def get(self, request):
        """Muestra el formulario de registro vacío."""
        form = RegistroPacienteForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        """Procesa el envío del formulario y crea el User y el Paciente."""
        form = RegistroPacienteForm(request.POST)
        
        if form.is_valid():
            try:
                # 1. Obtener los datos limpios del formulario
                rut = form.cleaned_data['rut']
                email = form.cleaned_data['email']
                nombre = form.cleaned_data['nombre']
                apellido = form.cleaned_data['apellido']
                
                # Obtener el teléfono del formulario (necesario para la contraseña)
                telefono = form.cleaned_data['telefono'] # Asumo que 'telefono' está en RegistroPacienteForm
                
                # 2. Definir la contraseña: los últimos 4 dígitos del teléfono
                clave_inicial = telefono[-4:] if len(telefono) >= 4 else "0000"
                
                # 3. Crear el User de Django
                user = User.objects.create_user(
                    username=rut, # Usamos el RUT como nombre de usuario único
                    email=email,
                    first_name=nombre, 
                    last_name=apellido,
                    # 🚨 ¡CORRECCIÓN CLAVE! Usamos la clave_inicial. Django hashea esto automáticamente.
                    password=clave_inicial 
                )
                
                # 4. Crear el Perfil (si es necesario)
                perfil, created = Perfil.objects.get_or_create(user=user)
                
                # 5. Crear el Paciente (guardamos el formulario con los demás datos)
                paciente = form.save(commit=False)
                paciente.perfil = perfil 
                paciente.save() 
                
                messages.success(request, f"¡Registro exitoso! Ya puedes iniciar sesión con tu RUT y la clave **{clave_inicial}** (los 4 últimos dígitos de tu celular).")
                
                # Redirigir al login
                return redirect(reverse('usuarios:autenticar_paciente'))

            except Exception as e:
                # Si falla la creación, intenta eliminar el User creado (para evitar huérfanos)
                if 'user' in locals(): 
                    user.delete() 
                messages.error(request, f"Error al crear el perfil de paciente. Contacte a soporte. Error: {e}")
                
        # Si el formulario no es válido o hay un error
        return render(request, self.template_name, {'form': form})