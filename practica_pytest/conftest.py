import pytest

from carrito import Carrito


@pytest.fixture
def carrito_vacio():
    return Carrito()


@pytest.fixture
def carrito_con_dos_productos():
    carrito = Carrito()
    carrito.agregar("Filtro de aceite", 45000, 2)
    carrito.agregar("Pastillas de freno", 120000, 1)
    return carrito

@pytest.fixture
def carrito_con_descuento_pendiente():
    carrito = Carrito()
    carrito.agregar("Llanta rin 15", 80000, 1)
    return carrito