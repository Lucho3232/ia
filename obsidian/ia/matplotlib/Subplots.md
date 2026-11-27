`subplots()` es una función de Matplotlib que permite crear varios gráficos dentro de una misma figura, organizándolos en filas y columnas.

Es útil para comparar diferentes gráficos sin tener que abrir una figura independiente para cada uno.

### 1. Sintaxis

```
import matplotlib.pyplot as plt

fig, ax = plt.subplots(filas, columnas)
```

- `fig`: representa la figura completa que contiene todos los gráficos.
    
- `ax`: representa los ejes donde se dibujan los gráficos.
    
- `filas`: cantidad de filas.
    
- `columnas`: cantidad de columnas.
    

### 2. Ejemplo

```
import matplotlib.pyplot as plt

fig, ax = plt.subplots(2, 2)

ax[0, 0].plot([1, 2, 3], [1, 4, 9])
ax[0, 1].plot([1, 2, 3], [2, 4, 6])
ax[1, 0].plot([1, 2, 3], [3, 6, 9])
ax[1, 1].plot([1, 2, 3], [4, 8, 12])

plt.show()
```

En este caso:

- `2, 2` significa 2 filas y 2 columnas.
    
- Se crean 4 gráficos.
    
- `ax[0, 0]` accede al gráfico de la primera fila y primera columna.
    
- `ax[0, 1]` accede al gráfico de la primera fila y segunda columna.
    
- `ax[1, 0]` accede al gráfico de la segunda fila y primera columna.
    
- `ax[1, 1]` accede al gráfico de la segunda fila y segunda columna.
    

### 3. Diferencia entre `fig` y `ax`

- fig: es el contenedor general de todos los gráficos.
    
- ax: permite acceder a cada gráfico individualmente para modificarlo.
    

Por ejemplo:

```
ax[0, 0].set_title("Primer gráfico")
```

Esto establece un título para el primer gráfico.

---

## 1. `plt.subplot2grid()`

Permite crear gráficos dentro de una cuadrícula y controlar cuánto espacio ocupa cada uno.

Sintaxis:

```
plt.subplot2grid((filas, columnas), (fila, columna), rowspan=..., colspan=...)
```

- `(3, 3)`: define una cuadrícula de 3 filas y 3 columnas.
    
- `(0, 0)`: indica dónde comienza el gráfico.
    
- `rowspan`: cantidad de filas que ocupa.
    
- `colspan`: cantidad de columnas que ocupa.
    

Ejemplo:

```
plt.subplot2grid((3,3), (0,0), rowspan=2, colspan=2)plt.plot(x, x**2)
```


## 2. `plt.subplot()`

Permite dividir una figura en filas y columnas y seleccionar en qué posición queremos colocar cada gráfico.

Sintaxis:

```
plt.subplot(filas, columnas, posicion)
```

Por ejemplo:

```
plt.subplot(2, 2, 1)
plt.plot(x, x)
plt.subplot(2, 2, 2)
plt.plot(x, x**2)
plt.subplot(2, 2, 3)
plt.plot(x, x**3)
plt.subplot(2, 2, 4)
plt.plot(x, x**4)
plt.show()
```