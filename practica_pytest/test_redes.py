import pytest

from redes import mascara_decimal
from redes import hosts_utiles, mascara_decimal


def test_mascara_en_los_extremos():
    assert mascara_decimal(0) == "0.0.0.0"
    assert mascara_decimal(32) == "255.255.255.255"


@pytest.mark.parametrize(
    "prefijo, esperada",
    [(0, "0.0.0.0"), (1, "128.0.0.0"), (31, "255.255.255.254"), (32, "255.255.255.255")],
    ids=["sin bits en 1", "un solo bit", "un bit menos que el total", "todos los bits"],
)
def test_mascara_junto_a_los_extremos(prefijo, esperada):
    assert mascara_decimal(prefijo) == esperada


@pytest.mark.parametrize("prefijo", [-1, 33], ids=["debajo del limite", "encima del limite"])
def test_mascara_fuera_de_rango_es_rechazada(prefijo):
    with pytest.raises(ValueError, match="entre 0 y 32"):
        mascara_decimal(prefijo)

@pytest.mark.parametrize(
    "prefijo, esperados",
    [(24, 254), (26, 62), (27, 30), (29, 6), (30, 2)],
    ids=["red /24", "red /26", "red /27", "red /29", "enlace /30"],
)
def test_hosts_utiles(prefijo, esperados):
    assert hosts_utiles(prefijo) == esperados


@pytest.mark.parametrize("prefijo", [7, 31, 32, -1])
def test_hosts_utiles_fuera_de_rango(prefijo):
    with pytest.raises(ValueError):
        hosts_utiles(prefijo)