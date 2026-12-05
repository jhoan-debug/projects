from django.urls import path

from . import views

urlpatterns = [
    path("inicio/", views.inicio, name="inicio"),
    path("usuarios/", views.lista_usuarios, name="lista_usuarios"),
]
