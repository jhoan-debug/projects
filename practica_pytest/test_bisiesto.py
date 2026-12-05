import pytest

from bisiesto import es_bisiesto


@pytest.mark.parametrize(
    "anio, esperado",
    [
        # Los 5 casos mínimos del ejercicio
        (2000, True),
        (1900, False),
        (2024, True),
        (2023, False),
        (2100, False),
        # Casos propios
        (2020, True),    # año reciente divisible por 4
        (1800, False),   # divisible por 100 pero no por 400
        (2400, True),    # divisible por 400
        (2001, False),   # año normal
    ],
    ids=["2000 por 400", "1900 por 100", "2024 por 4", "2023 normal", "2100 por 100",
         "2020 por 4", "1800 por 100", "2400 por 400", "2001 normal"],
)
def test_es_bisiesto(anio, esperado):
    assert es_bisiesto(anio) == esperado