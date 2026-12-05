def clasificar_nota(nota):
    """Escala de 0.0 a 5.0. Desde 3.0 inclusive se aprueba."""
    if not 0 <= nota <= 5:
        raise ValueError("La nota debe estar entre 0.0 y 5.0.")
    if nota >= 3.0:
        return "Aprobado"
    return "No aprobado"