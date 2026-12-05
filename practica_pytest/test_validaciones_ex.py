import pytest
from validaciones import es_celular_colombiano

@pytest.mark.parametrize(
    "celular_cliente, es_valido",
    [
        ("3999999999", True),
        ("3000000000", True),
        ("", False),
        ("300 123 4567", False),
        ("+573001234567", False),
        ("2999999999", False),
        ("4000000000", False),
        ("310123456a", False),
    ],
    ids=[
        "limite alto 3999999999",
        "limite bajo 3000000000",
        "campo vacio",
        "con espacios",
        "con indicativo +57",
        "empieza por 2",
        "empieza por 4",
        "letra al final",
    ],
)
def test_celular_del_cliente_en_la_cotizacion(celular_cliente, es_valido):
    assert es_celular_colombiano(celular_cliente) == es_valido