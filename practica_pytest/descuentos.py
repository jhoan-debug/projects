def precio_con_descuento(precio_vehiculo, porcentaje):
    if precio_vehiculo < 0:
        raise ValueError("El precio del vehículo no puede ser negativo.")
    if not 0 <= porcentaje <= 100:
        raise ValueError("El descuento debe estar entre 0 y 100.")
    return round(precio_vehiculo * (1 - porcentaje / 100), 2)