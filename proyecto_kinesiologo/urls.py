"""
URL configuration for proyecto_kinesiologo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


# proyecto_kinesiologo/urls.py

from django.contrib import admin
from django.urls import path, include

# Ya no necesitamos 'views as auth_views' porque no usamos la vista estándar de Django
# from django.contrib.auth import views as auth_views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    #  CORRECCIÓN CLAVE: El path 'login/' apunta a la app 'usuarios' 
    # Esto resuelve la URL definida por LOGIN_URL en settings.py
    path('login/', include('usuarios.urls')), # Esto incluirá path('login/', views.autenticar_paciente)
    
    # 1. El resto de URLs de Autenticación de Django (logout, password_change, etc.)
    # Ya no incluimos el login aquí para evitar conflictos, pero mantenemos el resto.
    path('', include('django.contrib.auth.urls')), 
    
    # 2. Tus apps (manteniendo los namespaces)
    path('citas/', include('citas.urls', namespace='citas')),
    path('pacientes/', include('pacientes.urls', namespace='pacientes')),
    path('evaluaciones/', include('evaluaciones.urls', namespace='evaluaciones')), 
    path('usuarios/', include('usuarios.urls', namespace='usuarios')), # Mantener esta línea es vital para el namespace 'usuarios'
]