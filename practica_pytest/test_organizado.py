import pytest

from descuentos import precio_con_descuento


@pytest.mark.lento
def test_cotizacion_marcada_como_lenta():
    assert precio_con_descuento(40000000, 50) == 20000000


@pytest.mark.skip(reason="La función del IVA de los vehículos aún no está escrita")
def test_iva_pendiente():
    assert False


@pytest.mark.xfail(reason="Pendiente: aún no se decide cómo redondear descuentos con decimales")
def test_descuento_con_decimales():
    assert precio_con_descuento(100, 33.333) == 66.66