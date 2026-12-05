import pytest

from descuentos import precio_con_descuento

#def test_descuento_del_10_por_ciento_en_un_sedan():
    #assert precio_con_descuento(60000000, 10) == 54000000

#def probar_descuento():
#    assert precio_con_descuento(80000000, 25) == 60000000

#def test_precio_cero_da_cero():
#    assert precio_con_descuento(0, 50) == 0



def test_mensaje_de_precio_negativo():
    with pytest.raises(ValueError, match="negativo"):
        precio_con_descuento(-5, 10)
"""
def test_sin_descuento_deja_el_precio_igual():
    assert precio_con_descuento(50000000, 0) == 50000000

def test_descuento_total_deja_el_precio_en_cero():
    assert precio_con_descuento(50000000, 100) == 0

def test_precio_negativo_es_rechazado():
    with pytest.raises(ValueError):
        precio_con_descuento(-1, 10)

def test_descuento_mayor_a_100_es_rechazado():
    with pytest.raises(ValueError, match="entre 0 y 100"):
        precio_con_descuento(50000000, 150)

def test_descuento_del_25_por_ciento_en_una_camioneta():
    assert precio_con_descuento(80000000, 25) == 60000000





def test_mensaje_de_precio_negativo():
    with pytest.raises(ValueError, match="negativo"):
        precio_con_descuento(-5, 10)

def test_descuento_rechazado():
    with pytest.raises(ValueError, match="Descuento rechazado, no es posible calcular un descuento negativo"):
        precio_con_descuento(1000,-5)
        """