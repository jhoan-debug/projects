import pytest
from django.contrib.auth.models import Permission
from django.core.files.uploadedfile import SimpleUploadedFile

from app_cartelera.models import Pelicula

CLAVE = "Clave#2026"


@pytest.fixture(autouse=True)
def media(settings, tmp_path):
    # los pósters de las pruebas van a una carpeta temporal
    settings.MEDIA_ROOT = tmp_path


@pytest.fixture
def foto():
    return SimpleUploadedFile("foto.png", b"datos", content_type="image/png")


@pytest.fixture
def usuario(django_user_model):
    return django_user_model.objects.create_user("ana", "ana@correo.example", CLAVE)


@pytest.fixture
def sesion(client, usuario):
    client.force_login(usuario)
    return client


@pytest.fixture
def gestor(django_user_model):
    u = django_user_model.objects.create_user("carlos", "carlos@correo.example", CLAVE)
    u.user_permissions.add(Permission.objects.get(codename="add_pelicula"))
    return u


@pytest.fixture
def sesion_gestor(client, gestor):
    client.force_login(gestor)
    return client


@pytest.fixture
def peli(db, foto):
    return Pelicula.objects.create(titulo="Cielo de Cali", imagen=foto)