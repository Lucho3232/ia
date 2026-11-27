
Módulo de la **librería estándar de Python** (no requiere instalación con `pip`) diseñado para **compresión y descompresión de datos** (usando el algoritmo *DEFLATE*) y cálculo rápido de **sumas de verificación (*checksums* / hashes)** como `crc32` y `adler32`.

> [!info] Uso principal en Machine Learning
> Aunque su propósito original es comprimir archivos y streams en memoria, en Ciencia de Datos se usa muchísimo su función `crc32()` para generar **hashes deterministas rápidos** que permiten dividir datasets (`train`/`test` split) de forma reproducible e inmutable por ID.

---
importar crc32:

```python
from zlib import crc32
```
## Funciones principales

### 1. Hashes / Checksums (Verificación e IDs)

| Función | Qué hace | Rango / Salida |
| :--- | :--- | :--- |
| **`zlib.crc32(data)`** | Calcula un hash *Cyclic Redundancy Check* de 32 bits. | Entero sin signo entre `0` y $2^{32} - 1$ (`4,294,967,295`). |
| **`zlib.adler32(data)`** | Calcula un checksum Adler-32 (más rápido que `crc32`, pero menos uniforme para hashing). | Entero sin signo de 32 bits. |

### 2. Compresión en memoria

| Función | Qué hace |
| :--- | :--- |
| **`zlib.compress(bytes, level=-1)`** | Comprime una secuencia de `bytes`. `level` va de `0` (sin compresión) a `9` (máxima compresión). |
| **`zlib.decompress(bytes)`** | Descomprime datos previamente comprimidos con `zlib`. |

---

## Ejemplos de uso

```python
import zlib
import numpy as np

# 1. Calcular un hash determinista (ej. para split de datasets por ID)
id_usuario = np.int64(1042)
hash_valor = zlib.crc32(id_usuario)
print(hash_valor)  # Siempre devuelve exactamente el mismo número entero

# Verificar si cae en el 20% inferior del rango de 32 bits
es_test = hash_valor < 0.2 * 2**32

# 2. Hashear texto (requiere convertir a bytes con .encode())
texto = b"hola mundo"
print(zlib.crc32(texto))

# 3. Comprimir y descomprimir datos en memoria
datos_originales = b"Python para Machine Learning " * 100
comprimido = zlib.compress(datos_originales, level=6)
descomprimido = zlib.decompress(comprimido)

print(f"Original: {len(datos_originales)} bytes -> Comprimido: {len(comprimido)} bytes")
```