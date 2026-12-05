def calcular_iva(precio_sin_iva, tarifa=0.19):
    """Devuelve el valor del IVA (no el total) para un precio sin impuesto."""
    if precio_sin_iva < 0:
        raise ValueError("El precio sin iva no puede ser negativo.")
    return round(precio_sin_iva * tarifa, 2)