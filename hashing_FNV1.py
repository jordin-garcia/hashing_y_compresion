def calcular_hash_fnv1(mensaje):
    # Constantes FNV-1 para 32 bits
    FNV_PRIME_32 = 16777619
    FNV_OFFSET_BASIS_32 = 2166136261

    # Convertir mensaje a bytes
    mensaje_bytes = mensaje.encode("utf-8")

    # Inicializar hash con el offset basis
    hash_value = FNV_OFFSET_BASIS_32

    # Procesar cada byte
    for byte in mensaje_bytes:
        # FNV-1: multiplicar primero, luego XOR
        hash_value = hash_value * FNV_PRIME_32
        hash_value = hash_value ^ byte
        # Mantener en 32 bits
        hash_value = hash_value & 0xFFFFFFFF

    return hex(hash_value)
