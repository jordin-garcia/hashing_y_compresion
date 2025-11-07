# Programa de Hashing y Compresión RLE

Programa de consola que implementa algoritmos de hashing y compresión.

## 📋 Funcionalidades

El programa solicita un mensaje al usuario y automáticamente ejecuta dos operaciones:

### 1. 🔐 Hashing FNV-1 (Fowler-Noll-Vo)
- Calcula el hash FNV-1 del mensaje
- Muestra el hash generado en formato hexadecimal
- Funciona con cualquier mensaje

### 2. 🗜️ Compresión RLE (Run-Length Encoding)
- Comprime el mensaje usando codificación de longitud de ejecución
- Muestra el tamaño antes y después de la compresión
- Verifica la descompresión
- Indica si la compresión fue efectiva

## 🚀 Cómo Usar

### Ejecución del Programa

```bash
python main.py
```

El programa solicitará un mensaje y automáticamente generará:
- Hash FNV-1
- Compresión RLE

Todo con el mismo mensaje ingresado.

### Estructura de Archivos

```
hashing_y_compresion/
├── main.py                     # Programa principal
├── hashing_FNV1.py             # Implementación de FNV-1
├── compresion_RLE.py           # Implementación de RLE
├── README.md                   # Este archivo
├── INSTRUCCIONES.txt           # Guía de uso
├── mensaje_optimo.txt          # Mensaje de prueba óptimo
├── mensaje_no_optimo.txt       # Mensaje de prueba no óptimo
└── EXPLICACION_MENSAJES.txt    # Explicación de los mensajes
```

### Ejecución Individual de Módulos

También puedes ejecutar cada módulo de forma independiente:

```bash
# Hashing FNV-1
python hashing_FNV1.py

# Compresión RLE
python compresion_RLE.py
```

## 💡 Ejemplo de Uso

```
PROGRAMA DE HASHING Y COMPRESION
Estructura de Datos II

Ingrese un mensaje para procesar:
> Hoooooola amigos! Bienvenidos...

PROCESANDO MENSAJE...

------------------------------------------------------------
1. HASHING FNV-1
------------------------------------------------------------
Mensaje original:  Hoooooola amigos! Bienvenidos...
Hash FNV-1:        0x715edd2e
Longitud hash:     8 digitos hexadecimales

------------------------------------------------------------
2. COMPRESION RLE (Run-Length Encoding)
------------------------------------------------------------
Mensaje original:      Hoooooola amigos! Bienvenidos...
Mensaje comprimido:    H6ola amigos! Bienvenidos...
Tamanio original:      3069 bytes
Tamanio comprimido:    2712 bytes
Tasa de compresion:    11.63%
Eficiencia:            Compresion efectiva
Verificacion:          Correcta

PROCESAMIENTO COMPLETADO
```

## 🧪 Mensajes de Prueba

El proyecto incluye dos archivos con mensajes de prueba:

### `mensaje_optimo.txt` - ✅ Funciona PERFECTAMENTE con RLE
- Contenido: Texto con muchas letras repetidas consecutivamente
- Incluye expresiones como: "Hoooooola", "muuuuuy", "síííííí", etc.
- **Hash FNV-1:** ✓ Funciona (genera hash correcto)
- **RLE:** ✓ **11.63% de compresión** - BUENO

Este mensaje tiene muchas repeticiones consecutivas, ideal para RLE.

### `mensaje_no_optimo.txt` - ❌ NO funciona con compresión RLE
- Contenido: Texto normal sin repeticiones (366 caracteres)
- **Hash FNV-1:** ✓ Funciona (genera hash correcto)
- **RLE:** ✗ **0% de compresión** - MALO

Este mensaje no tiene repeticiones consecutivas, RLE no puede comprimir nada.

Para más detalles, consulta el archivo `EXPLICACION_MENSAJES.txt`.

## 📚 Requisitos

- Python 3.6 o superior
- Librerías estándar de Python (no requiere instalaciones adicionales)

## 🔍 Detalles Técnicos

### Hashing FNV-1
- Implementación de 32 bits
- FNV Prime: 16777619
- FNV Offset Basis: 2166136261
- Genera hash hexadecimal de 8 dígitos

### Compresión RLE
- Codifica secuencias de caracteres repetidos
- Formato: [número][caracter]
- Ejemplo: "aaaaaaa" → "7a"
- Más eficiente con muchos caracteres consecutivos repetidos

## 👨‍💻 Autor
- Jordin García

Estructura de Datos II - Universidad Rafael Landívar
