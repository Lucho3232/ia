## ¿Qué es urllib.request?

`urllib.request` es un módulo de la biblioteca estándar de Python que permite acceder a recursos de Internet mediante URLs.

Permite realizar solicitudes HTTP y HTTPS para obtener información o descargar archivos.

No necesita instalarse mediante `pip`, porque viene incluido con Python.

## Funciones principales

### Descargar un archivo

```python
import urllib.request

urllib.request.urlretrieve(
    "https://example.com/dataset.csv",
    "dataset.csv"
)
```

`urlretrieve()` descarga un recurso desde una URL y lo guarda en la ubicación indicada.

Recibe principalmente dos argumentos:

- URL: dirección del recurso que queremos descargar.
    
- Filename: ruta donde queremos guardar el archivo.
    

### Abrir una URL

```python
respuesta = urllib.request.urlopen(
    "https://example.com"
)
```

`urlopen()` realiza una solicitud y devuelve un objeto de respuesta que permite leer los datos recibidos.

Por ejemplo:

```python
contenido = respuesta.read()
```

Lee el contenido de la respuesta.

### Utilizar headers

Las solicitudes HTTP pueden incluir encabezados (_headers_) que proporcionan información adicional al servidor.

Por ejemplo, podemos indicar qué tipo de contenido esperamos recibir o qué agente está realizando la solicitud.

Esto se puede hacer mediante `urllib.request.Request`.

## Diferencia entre urlretrieve() y urlopen()

|Función|Uso|
|---|---|
|`urlretrieve()`|Descarga un recurso y lo guarda directamente en un archivo.|
|`urlopen()`|Abre una URL y permite acceder a la respuesta para procesarla.|

## ¿Qué es HTTP y HTTPS?

Son protocolos utilizados para la comunicación entre clientes y servidores.

- HTTP: permite transferir información mediante solicitudes y respuestas.
    
- HTTPS: utiliza cifrado TLS para proteger la comunicación.
    

Python puede utilizar ambos protocolos mediante `urllib.request`.

## Manejo de errores

Al realizar solicitudes pueden ocurrir errores, por ejemplo:

- No existe el recurso solicitado (404).
    
- El servidor rechaza la solicitud.
    
- No hay conexión a Internet.
    
- Se agota el tiempo de espera.
    

`urllib.error` proporciona excepciones para gestionar estos problemas, como `HTTPError` y `URLError`.

**Idea clave:** `urllib.request` permite que Python se comunique con servidores web para obtener información y descargar recursos.