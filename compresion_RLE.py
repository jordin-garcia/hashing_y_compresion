def comprimir_rle(texto):
    if not texto:
        return ""

    comprimido = []
    i = 0

    while i < len(texto):
        # Contar caracteres consecutivos iguales
        caracter_actual = texto[i]
        contador = 1

        while i + contador < len(texto) and texto[i + contador] == caracter_actual:
            contador += 1

        # Agregar al resultado
        if contador > 1:
            comprimido.append(f"{contador}{caracter_actual}")
        else:
            comprimido.append(caracter_actual)

        i += contador

    return "".join(comprimido)


def descomprimir_rle(texto_comprimido):
    if not texto_comprimido:
        return ""

    descomprimido = []
    i = 0

    while i < len(texto_comprimido):
        # Verificar si es un dígito ASCII (0-9)
        if texto_comprimido[i] in "0123456789":
            # Leer el número completo
            numero = ""
            while i < len(texto_comprimido) and texto_comprimido[i] in "0123456789":
                numero += texto_comprimido[i]
                i += 1

            # Leer el caracter
            if i < len(texto_comprimido):
                caracter = texto_comprimido[i]
                descomprimido.append(caracter * int(numero))
                i += 1
        else:
            # Caracter sin comprimir
            descomprimido.append(texto_comprimido[i])
            i += 1

    return "".join(descomprimido)
