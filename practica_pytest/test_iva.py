import pytest

from iva import calcular_iva


def test_iva_del_19_por_ciento_por_defecto():
    assert calcular_iva(60000000) == 11400000


def test_iva_con_tarifa_del_5_por_ciento():
    assert calcular_iva(60000000, 0.05) == 3000000


def test_iva_de_valor_negativo_es_rechazado():
    with pytest.raises(ValueError):
        calcular_iva(-100)