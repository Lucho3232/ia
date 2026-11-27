
## ¿Qué es pathlib?

`pathlib` es un módulo de Python que permite trabajar con rutas del sistema de archivos mediante objetos.

Una ruta (_Path_) representa la ubicación de un archivo o directorio.

Su ventaja principal es que permite manipular rutas de forma más sencilla y legible que concatenando cadenas de texto.

## ¿Qué es un objeto Path?

Un objeto `Path` representa una ruta y proporciona métodos para consultar y modificar elementos del sistema de archivos.

```python
from pathlib import Path

ruta = Path("datasets/housing.csv")
```

En este ejemplo, `ruta` es un objeto `Path` que representa la ubicación del archivo.

## Métodos y propiedades importantes

### Comprobar si existe una ruta

```python
ruta.exists()
```

Devuelve `True` si la ruta existe y `False` si no existe.

### Comprobar si es un archivo

```python
ruta.is_file()
```

Comprueba si la ruta corresponde a un archivo.

### Comprobar si es un directorio

```python
ruta.is_dir()
```

Comprueba si la ruta corresponde a una carpeta.

### Crear directorios

```python
Path("datasets").mkdir()
```

Crea un directorio.

También admite argumentos:

- `parents=True`: crea los directorios superiores que falten.
    
- `exist_ok=True`: evita un error si el directorio ya existe.
    

### Obtener el nombre del archivo

```python
ruta.name
```

Devuelve `housing.csv`.

### Obtener la extensión

```python
ruta.suffix
```

Devuelve `.csv`.

### Obtener el directorio padre

```python
ruta.parent
```

Devuelve `datasets`.

### Leer y escribir archivos

```python
ruta.read_text()
```

Lee el contenido de un archivo de texto.

```python
ruta.write_text("Hola mundo")
```

Escribe texto en un archivo (y reemplaza su contenido anterior).

## Ventajas de pathlib

- Permite trabajar con rutas de manera intuitiva.
    
- Evita concatenar manualmente separadores como `/` o `\`.
    
- Facilita comprobar si existen archivos y carpetas.
    
- Funciona en distintos sistemas operativos.
    

**Idea clave:** `pathlib` sirve para representar, consultar y manipular rutas del sistema de archivos.