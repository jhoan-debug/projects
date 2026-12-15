from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import NuevaClaveForm

urlpatterns = [
    path('activar/<uidb64>/<token>/', views.activar, name='activar'),
    path('recuperar/', auth_views.PasswordResetView.as_view(
        template_name='app_usuarios/recuperar.html',
        email_template_name='app_usuarios/correo_recuperar.txt',
        subject_template_name='app_usuarios/asunto_recuperar.txt',
    ), name='password_reset'),
    path('recuperar/enviado/', auth_views.PasswordResetDoneView.as_view(
        template_name='app_usuarios/aviso.html',
        extra_context={'mensaje': 'Si el correo está registrado, recibirá un enlace.'},
    ), name='password_reset_done'),
    path('restablecer/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='app_usuarios/nueva_clave.html',
        form_class=NuevaClaveForm,
    ), name='password_reset_confirm'),
    path('restablecer/listo/', auth_views.PasswordResetCompleteView.as_view(
        template_name='app_usuarios/aviso.html',
        extra_context={'mensaje': 'Su contraseña se cambió. Ya puede iniciar sesión.'},
    ), name='password_reset_complete'),
    path('registro/', views.registro, name='registro'),
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    path('perfil/', views.perfil, name='perfil'),
    path('mascotas/nueva/', views.nueva_mascota, name='nueva_mascota'),
]