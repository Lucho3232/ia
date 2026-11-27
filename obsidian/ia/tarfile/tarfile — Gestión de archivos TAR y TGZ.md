## ¿Qué es tarfile?

`tarfile` es un módulo de Python que permite leer, crear y extraer archivos TAR.

TAR (_Tape Archive_) es un formato que permite agrupar varios archivos y directorios en un único archivo.

También puede trabajar con archivos comprimidos, como `.tar.gz` y `.tgz`.

**Importante:** TAR por sí mismo agrupa archivos, pero no necesariamente los comprime. GZIP es el mecanismo de compresión que suele utilizarse junto con TAR.

## Abrir un archivo TAR

```python
import tarfile

archivo = tarfile.open("datos.tar")
```

Abre un archivo TAR para trabajar con su contenido.

También podemos utilizar `with`, que se encarga de cerrar el archivo automáticamente al terminar:

```python
with tarfile.open("datos.tar") as archivo:
    ...
```

## Modos de apertura

El argumento `mode` permite especificar cómo queremos abrir el archivo.

|Modo|Función|
|---|---|
|`"r"`|Leer un archivo TAR sin compresión.|
|`"r:gz"`|Leer un TAR comprimido con GZIP.|
|`"r:bz2"`|Leer un TAR comprimido con BZIP2.|
|`"r:xz"`|Leer un TAR comprimido con XZ.|
|`"w"`|Crear un TAR sin compresión.|
|`"w:gz"`|Crear un TAR comprimido con GZIP.|

También existen modos para agregar archivos y otras variantes.

## Operaciones principales

### Extraer todos los archivos

```python
archivo.extractall(path="datasets", filter="data")
```

Extrae todo el contenido dentro del directorio indicado.

**path**: es la ruta en la que queremos extraer el archivo.

**filter="data"**: se usa "data" para indicar que el archivo comprimido solo contiene información pura (como CSV, imágenes, textos o código) y **no** archivos de configuración de un sistema operativo. Además, el programa asume que no necesitas conservar permisos de administrador. Mucha mayor seguridad.

### Extraer un archivo específico

```python
archivo.extract("housing/housing.csv", path="datasets")
```

Extrae solamente el archivo indicado.

### Consultar el contenido

```python
archivo.getnames()
```

Devuelve una lista con los nombres de los archivos y directorios que contiene el TAR.

### Obtener información de un archivo

```python
archivo.getmember("housing/housing.csv")
```

Obtiene información sobre un miembro específico del archivo TAR.

### Agregar un archivo

```python
with tarfile.open("datos.tar", "w") as archivo:
    archivo.add("documento.txt")
```

Crea un archivo TAR y agrega `documento.txt`.

## Precaución de seguridad

Los archivos comprimidos pueden contener rutas maliciosas que intenten extraer archivos fuera del directorio previsto.

Por eso, al extraer archivos de fuentes externas, es importante utilizar las medidas de seguridad de Python, como los filtros de extracción.

**Idea clave:** `tarfile` permite inspeccionar, crear y extraer archivos agrupados en formatos TAR y TAR comprimidos.