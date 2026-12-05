import pytest

def test_carrito_nuevo_esta_vacio(carrito_vacio):
    assert carrito_vacio.total() == 0
    assert carrito_vacio.unidades() == 0


def test_agregar_suma_unidades(carrito_vacio):
    carrito_vacio.agregar("Bujía", 12000, 3)
    assert carrito_vacio.unidades() == 3
    assert carrito_vacio.total() == 36000


def test_agregar_el_mismo_producto_acumula(carrito_con_dos_productos):
    carrito_con_dos_productos.agregar("Pastillas de freno", 120000, 2)
    assert carrito_con_dos_productos.unidades() == 5


def test_total_con_dos_productos(carrito_con_dos_productos):
    assert carrito_con_dos_productos.total() == 210000


def test_quitar_producto(carrito_con_dos_productos):
    carrito_con_dos_productos.quitar("Filtro de aceite")
    assert carrito_con_dos_productos.total() == 120000


def test_quitar_producto_inexistente_no_falla(carrito_vacio):
    carrito_vacio.quitar("Nada")        # no debe lanzar error
    assert carrito_vacio.unidades() == 0


@pytest.mark.parametrize("cantidad", [0, -1, -10])
def test_cantidad_invalida(carrito_vacio, cantidad):
    with pytest.raises(ValueError):
        carrito_vacio.agregar("Bujía", 12000, cantidad)

def test_carrito_grande_tiene_el_total_esperado(carrito_vacio):
    repuestos = [
        "Bujía", "Filtro de aire", "Filtro de aceite", "Bombillo", "Limpiaparabrisas",
        "Correa", "Manguera", "Fusible", "Tapa de aceite", "Ambientador",
    ]
    # Precios 1000, 2000, ... 10000, una unidad de cada repuesto
    for numero, nombre in enumerate(repuestos, start=1):
        carrito_vacio.agregar(nombre, 1000 * numero, 1)

    assert carrito_vacio.unidades() == 10
    assert carrito_vacio.total() == 55000

def test_total_del_carrito_con_un_producto(carrito_con_descuento_pendiente):
    assert carrito_con_descuento_pendiente.total() == 80000