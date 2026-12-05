import pytest
from django.urls import reverse

from conftest import CLAVE

pytestmark = pytest.mark.django_db


def test_raiz_va_al_login(client):
    r = client.get("/")
    assert r.status_code == 302
    assert r.url == reverse("login")


def test_login_bueno(client, usuario):
    r = client.post(reverse("login"), {"username": "ana", "password": CLAVE})
    assert r.status_code == 302
    assert r.url == reverse("inicio")


@pytest.mark.parametrize(
    "user, clave",
    [("ana", "mala"), ("nadie", CLAVE), ("", ""), ("ana", "")],
    ids=["clave mala", "no existe", "vacios", "sin clave"],
)
def test_login_malo(client, usuario, user, clave):
    r = client.post(reverse("login"), {"username": user, "password": clave})
    assert r.status_code == 200
    assert "_auth_user_id" not in client.session


def test_inicio_pide_sesion(client):
    r = client.get(reverse("inicio"))
    assert r.status_code == 302
    assert r.url.startswith(reverse("login"))


def test_inicio_saluda(sesion):
    r = sesion.get(reverse("inicio"))
    assert r.status_code == 200
    assert "Bienvenido, ana" in r.content.decode()


def test_con_sesion_no_ve_login(sesion):
    r = sesion.get(reverse("login"))
    assert r.status_code == 302
    assert r.url == reverse("inicio")


def test_logout(sesion):
    r = sesion.post(reverse("logout"))
    assert r.status_code == 302
    assert r.url == reverse("login")
    assert "_auth_user_id" not in sesion.session


def test_logout_con_get(sesion):
    assert sesion.get(reverse("logout")).status_code == 405