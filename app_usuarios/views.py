from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.tokens import default_token_generator
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import url_has_allowed_host_and_scheme, urlsafe_base64_decode, urlsafe_base64_encode
from django.views.decorators.http import require_POST

from .models import Mascota, Perfil
from .permisos import crear_roles

CAMPOS_REGISTRO = ("username", "first_name", "last_name", "email", "telefono", "direccion", "barrio")


def validar_registro(datos, password, password2):
    """Devuelve una lista con los mensajes de error (vacía si todo está bien)."""
    errores = []

    if not datos["username"]:
        errores.append("El nombre de usuario es obligatorio.")
    elif len(datos["username"]) > 150:
        errores.append("El nombre de usuario no puede superar los 150 caracteres.")
    elif User.objects.filter(username__iexact=datos["username"]).exists():
        errores.append("Ese nombre de usuario ya está en uso.")

    if not datos["first_name"]:
        errores.append("El nombre es obligatorio.")

    correo = datos["email"]
    if "@" not in correo or "." not in correo.split("@")[-1]:
        errores.append("El correo electrónico no es válido.")
    elif User.objects.filter(email__iexact=correo).exists():
        errores.append("Ya existe una cuenta con ese correo electrónico.")

    if datos["telefono"] and not datos["telefono"].isdigit():
        errores.append("El teléfono debe contener solo números.")

    if password != password2:
        errores.append("Las contraseñas no coinciden.")
    else:
        try:
            validate_password(password)
        except ValidationError as error:
            errores.extend(error.messages)

    # no se permiten espacios en usuario, correo ni contraseña
    for texto, nombre in ((datos["username"], "usuario"), (datos["email"], "correo"), (password, "contraseña")):
        if any(letra.isspace() for letra in texto):
            errores.append(f"No se permiten espacios en el campo {nombre}.")

    return errores

def enviar_enlace_activacion(request, usuario):
    uid = urlsafe_base64_encode(force_bytes(usuario.pk))
    token = default_token_generator.make_token(usuario)
    enlace = request.build_absolute_uri(reverse("activar", args=[uid, token]))
    send_mail(
        "Confirme su correo - Patitas del Valle",
        f"Hola {usuario.first_name}.\n\nPara activar su cuenta abra este enlace:\n{enlace}\n",
        None,
        [usuario.email],
    )


def activar(request, uidb64, token):
    try:
        usuario = User.objects.get(pk=urlsafe_base64_decode(uidb64).decode())
    except (ValueError, User.DoesNotExist):
        usuario = None

    if usuario and not usuario.is_active and default_token_generator.check_token(usuario, token):
        usuario.is_active = True
        usuario.save()
        login(request, usuario)
        messages.success(request, "Correo confirmado. Su cuenta ya está activa.")
        return redirect("inicio")

    messages.error(request, "El enlace no es válido o ya fue usado.")
    return redirect("login")


def registro(request):
    if request.user.is_authenticated:
        return redirect("inicio")

    errores = []
    datos = {}

    if request.method == "POST":
        datos = {campo: request.POST.get(campo, "").strip() for campo in CAMPOS_REGISTRO}
        password = request.POST.get("password", "")
        password2 = request.POST.get("password2", "")
        # Se revisa el texto tal como llegó, antes de quitarle espacios
        errores = validar_registro(datos, password, password2)
        for campo, nombre in (("username", "usuario"), ("email", "correo")):
            original = request.POST.get(campo, "")
            mensaje = f"No se permiten espacios en el campo {nombre}."
            if original != original.strip() and mensaje not in errores:
                errores.append(mensaje)
        for campo, nombre in (("telefono", "teléfono"), ("barrio", "barrio"), ("direccion", "dirección")):
            if request.POST.get(campo, "") and not datos[campo]:
                errores.append(f"El campo {nombre} no puede tener solo espacios.") 
#como tal ya hacia la validacion de lugar de entrega al momento de pedir un producto
        if not errores:
            usuario = User.objects.create_user(
                username=datos["username"],
                email=datos["email"],
                password=password,
                first_name=datos["first_name"],
                last_name=datos["last_name"],
                is_active=False,  # se activa al confirmar el correo
            )
            Perfil.objects.create(
                usuario=usuario,
                telefono=datos["telefono"],
                direccion=datos["direccion"],
                barrio=datos["barrio"],
            )
            cliente, _ = crear_roles()
            usuario.groups.add(cliente)

            try:
                enviar_enlace_activacion(request, usuario)
            except Exception as error:
                detalle = error.read().decode() if hasattr(error, "read") else ""
                print("ERROR CORREO:", error, detalle, flush=True)
                usuario.delete()
                errores.append("No pudimos enviar el correo de confirmación. Intente más tarde.")
            else:
                messages.info(request, "Le enviamos un enlace al correo. Ábralo para activar su cuenta.")
                return redirect("login")

    return render(request, "app_usuarios/registro.html", {"errores": errores, "datos": datos})

def iniciar_sesion(request):
    if request.user.is_authenticated:
        return redirect("inicio")

    siguiente = request.POST.get("next") or request.GET.get("next", "")
    error = None

    if request.method == "POST":
        usuario = authenticate(
            request,
            username=request.POST.get("username", "").strip(),
            password=request.POST.get("password", ""),
        )
        if usuario is not None:
            login(request, usuario)
            messages.success(request, f"Hola de nuevo, {usuario.first_name or usuario.username}.")
            destino_seguro = url_has_allowed_host_and_scheme(
                siguiente, allowed_hosts={request.get_host()}, require_https=request.is_secure()
            )
            if siguiente and destino_seguro:
                return redirect(siguiente)
            return redirect("inicio")
        error = "Usuario o contraseña incorrectos."
        pendiente = User.objects.filter(
            username=request.POST.get("username", "").strip(), is_active=False
        ).first()
        if pendiente and pendiente.check_password(request.POST.get("password", "")):
            error = "Primero confirme su correo con el enlace que le enviamos."

    return render(request, "app_usuarios/login.html", {"error": error, "siguiente": siguiente})

@login_required
@require_POST
def cerrar_sesion(request):
    logout(request)
    messages.info(request, "Su sesión se cerró correctamente.")
    return redirect("inicio")

@login_required
def perfil(request):
    perfil_cliente, _ = Perfil.objects.get_or_create(usuario=request.user)
    mascotas = Mascota.objects.filter(propietario=request.user)
    return render(request, "app_usuarios/perfil.html", {"perfil": perfil_cliente, "mascotas": mascotas})


@login_required
def nueva_mascota(request):
    errores = []
    datos = {}

    if request.method == "POST":
        datos = {campo: request.POST.get(campo, "").strip() for campo in ("nombre", "especie", "raza", "edad_anios")}
        especies_validas = [codigo for codigo, _ in Mascota.ESPECIES]

        if not datos["nombre"]:
            errores.append("El nombre de la mascota es obligatorio.")
        if datos["especie"] not in especies_validas:
            errores.append("Seleccione una especie válida.")
        if not datos["edad_anios"].isdigit() or int(datos["edad_anios"]) > 40:
            errores.append("La edad debe ser un número entero entre 0 y 40.")

        if not errores:
            Mascota.objects.create(
                propietario=request.user,
                nombre=datos["nombre"],
                especie=datos["especie"],
                raza=datos["raza"],
                edad_anios=int(datos["edad_anios"]),
            )
            messages.success(request, f"{datos['nombre']} fue registrado(a) correctamente.")
            return redirect("perfil")

    return render(
        request,
        "app_usuarios/mascota_form.html",
        {"errores": errores, "datos": datos, "especies": Mascota.ESPECIES},
    )