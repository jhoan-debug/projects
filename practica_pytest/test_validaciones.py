import pytest

from validaciones import es_celular_colombiano, es_correo_valido


@pytest.mark.parametrize(
    "correo, esperado",
    [
        ("ventas@autovalle.com", True),
        ("carlos.mejia@sena.edu.co", True),
        ("ventas@autovalle", False),        # sin punto en el dominio
        ("ventas@@autovalle.com", False),   # dos arrobas
        ("@autovalle.com", False),          # sin nombre de usuario
        ("ventas.autovalle.com", False),    # sin arroba
        ("", False),                        # vacío
    ],
)
def test_es_correo_valido(correo, esperado):
    assert es_correo_valido(correo) == esperado


@pytest.mark.parametrize(
    "telefono, esperado",
    [
        ("3101234567", True),
        ("3151234567", True),
        ("310123456", False),     # 9 dígitos
        ("31012345678", False),   # 11 dígitos
        ("2101234567", False),    # no empieza por 3
        ("31012345ab", False),    # letras
    ],
)
def test_es_celular_colombiano(telefono, esperado):
    assert es_celular_colombiano(telefono) == esperado