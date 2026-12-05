import pytest

from notas import clasificar_nota


@pytest.mark.parametrize(
    "nota, esperado",
    [
        (0.0, "No aprobado"),
        (2.9, "No aprobado"),
        (2.99, "No aprobado"),   # justo debajo del límite
        (3.0, "Aprobado"),       # el caso límite: exactamente 3.0
        (3.01, "Aprobado"),      # justo encima del límite
        (4.5, "Aprobado"),
        (5.0, "Aprobado"),
    ],
    ids=["cero", "2.9", "2.99", "limite 3.0", "3.01", "4.5", "maximo 5.0"],
)
def test_clasificar_nota(nota, esperado):
    assert clasificar_nota(nota) == esperado


@pytest.mark.parametrize("nota", [-0.1, 5.1], ids=["debajo de 0", "encima de 5"])
def test_nota_fuera_de_rango(nota):
    with pytest.raises(ValueError):
        clasificar_nota(nota)