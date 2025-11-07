from hashing_FNV1 import calcular_hash_fnv1
from compresion_RLE import comprimir_rle, descomprimir_rle
import sys


def main():
    print("\n" + "=" * 60)
    print(" " * 10 + "PROGRAMA DE HASHING Y COMPRESION")
    print("=" * 60)

    # Solicitar mensaje al usuario
    print("\nIngrese un mensaje para procesar:")
    mensaje = input("> ")

    if not mensaje:
        print("\nError: El mensaje no puede estar vacio.")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("PROCESANDO MENSAJE...")
    print("=" * 60)

    # ===================================================================
    # 1. HASHING FNV-1
    # ===================================================================
    print("\n" + "-" * 60)
    print("1. HASHING FNV-1")
    print("-" * 60)

    try:
        hash_resultado = calcular_hash_fnv1(mensaje)
        print(f"Mensaje original:  {mensaje[:80]}{'...' if len(mensaje) > 80 else ''}")
        print(f"Hash FNV-1:        {hash_resultado}")
        print(f"Longitud hash:     {len(hash_resultado) - 2} digitos hexadecimales")
    except Exception as e:
        print(f"Error al calcular hash: {e}")

    # ===================================================================
    # 2. COMPRESION RLE (Run-Length Encoding)
    # ===================================================================
    print("\n" + "-" * 60)
    print("2. COMPRESION RLE (Run-Length Encoding)")
    print("-" * 60)

    try:
        texto_comp_rle = comprimir_rle(mensaje)
        tamaño_original = len(mensaje.encode("utf-8"))
        tamaño_comp_rle = len(texto_comp_rle.encode("utf-8"))

        # Calcular tasa de compresión
        if tamaño_comp_rle < tamaño_original:
            tasa_rle = (1 - tamaño_comp_rle / tamaño_original) * 100
            eficiencia = "Compresion efectiva"
        elif tamaño_comp_rle == tamaño_original:
            tasa_rle = 0
            eficiencia = (
                "Compresion no efectiva (el tamaño es el mismo que el original)"
            )
        else:
            tasa_rle = ((tamaño_comp_rle / tamaño_original) - 1) * 100
            eficiencia = "Compresion no efectiva (el texto aumento de tamanio)"

        # Verificar descompresión
        texto_descomprimido = descomprimir_rle(texto_comp_rle)
        verificacion = "Correcta" if texto_descomprimido == mensaje else "Error"

        print(
            f"Mensaje original:      {mensaje[:60]}{'...' if len(mensaje) > 60 else ''}"
        )
        print(
            f"Mensaje comprimido:    {texto_comp_rle[:60]}{'...' if len(texto_comp_rle) > 60 else ''}"
        )
        print(f"Tamanio original:      {tamaño_original} bytes")
        print(f"Tamanio comprimido:    {tamaño_comp_rle} bytes")

        if tamaño_comp_rle < tamaño_original:
            print(f"Tasa de compresion:    {tasa_rle:.2f}%")
        elif tamaño_comp_rle == tamaño_original:
            print("Tasa de compresion:    0%")
        else:
            print(f"Incremento de tamanio: +{tasa_rle:.2f}%")

        print(f"Eficiencia:            {eficiencia}")
        print(f"Verificacion:          {verificacion}")
        print(
            "\nNota: RLE es mas efectivo con muchos caracteres consecutivos repetidos (ej: 'aaabbbbcccc')"
        )
    except Exception as e:
        print(f"Error en compresion RLE: {e}")

    # ===================================================================
    # RESUMEN FINAL
    # ===================================================================
    print("\n" + "=" * 60)
    print("PROCESAMIENTO COMPLETADO")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario.")
        print("Hasta luego!")
        sys.exit(0)
    except Exception as e:
        print(f"\nError fatal: {e}")
        sys.exit(1)
