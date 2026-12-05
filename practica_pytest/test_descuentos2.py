import pytest

from descuentos import precio_con_descuento


"""
def test_descuento_del_10_por_ciento():
    assert precio_con_descuento(70000000, 10) == 63000000


def test_descuento_del_25_por_ciento():
    assert precio_con_descuento(80000000, 25) == 60000000


def test_vehiculo_sin_descuento_conserva_su_precio():
    assert precio_con_descuento(35000000, 0) == 35000000


def test_descuento_total_deja_el_vehiculo_en_cero():
    assert precio_con_descuento(35000000, 100) == 0


def test_precio_de_vehiculo_negativo_es_rechazado():
    with pytest.raises(ValueError):
        precio_con_descuento(-1, 10)


def test_descuento_mayor_a_100_es_rechazado():
    with pytest.raises(ValueError, match="entre 0 y 100"):
        precio_con_descuento(35000000, 150)
        """


#def test_igual_cero():
#    assert precio_con_descuento(0, 50) == 0



def test_precio_negativo():
    with pytest.raises(ValueError, match="negativo"):
        precio_con_descuento(-5, 10)