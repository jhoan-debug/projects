from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import User
from django.shortcuts import render


@login_required
def inicio(request):
    return render(request, "app_autenticacion/inicio.html")


@login_required
@permission_required("auth.view_user", raise_exception=True)
def lista_usuarios(request):
    usuarios = User.objects.prefetch_related("groups").order_by("username")
    return render(request, "app_autenticacion/usuarios.html", {"usuarios": usuarios})
