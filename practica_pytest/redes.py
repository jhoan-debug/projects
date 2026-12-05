

def mascara_decimal(prefijo):
    if not 0 <= prefijo <= 32:
        raise ValueError("El prefijo debe estar entre 0 y 32.")
    bits = "1" * prefijo + "0" * (32 - prefijo)
    return ".".join(str(int(bits[i:i + 8], 2)) for i in range(0, 32, 8))


def hosts_utiles(prefijo):
    if not 8 <= prefijo <= 30:
        raise ValueError("Para esta calculadora el prefijo debe estar entre 8 y 30.")
    return 2 ** (32 - prefijo) - 2