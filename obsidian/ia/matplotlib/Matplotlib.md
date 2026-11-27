Matplotlib es una biblioteca de Python que permite crear gráficos, como gráficos de barras, líneas y dispersión.

Para instalar matplotlib debemos hacer **pip install matplotlib**

importar matplotlib: **import matplotlib.pyplot as plt**

**plt.plot(`[1,2,4,9,5,3]`)** -> dibuja un grafico donde los números son los valores y![[Pasted image 20261106084231.png]]
**plt.show()** : muestra el grafico

**plt.plot(`[-3, -2, 5, 0], [1, 6, 4, 3]`):** dibuja un grafico. El primer array son valores de x, y el segundo de y
![[Pasted image 20261106095756.png]]
**plt.axis(`[-4, 6, 0 7]`):** marca el limite del grafico -> `[xmin, xmax, ymin, ymax]`

**plt.title("Square function")** -> titulo que se le pone al grafico arriba

**plt.xlabel("x")** -> titulo del eje x

**plt.ylabel("y")** -> titulo del eje y

**plt.grid(True)** -> pone el grafico en cuadricula

**plt.savefig("my_square_function.png", transparent= True)** -> guarda el grafico en el disco


---
## Método `.plot()` en Pandas

> [!info] Dos formas equivalentes de llamarlo
> - Como parámetro: `df.plot(kind="bar", ...)`
> - Como sub-método directo: `df.plot.bar(...)` *(esta última suele dar mejor autocompletado en el IDE).*

---

### Argumentos principales de `.plot()`

| Argumento | Tipo / Valores frecuentes | Qué hace |
| :--- | :--- | :--- |
| **`kind`** | `'line'`, `'bar'`, `'barh'`, `'hist'`, `'box'`, `'kde'`, `'area'`, `'pie'`, `'scatter'`, `'hexbin'` | Define el tipo de gráfico (por defecto es `'line'`). |
| **`x`** | `str` (nombre de columna) | Columna que se usará para el eje horizontal (X). Si no se pasa, usa el índice. |
| **`y`** | `str` o `list[str]` | Columna o lista de columnas que se graficarán en el eje vertical (Y). |
| **`figsize`** | `tuple` `(ancho, alto)` | Tamaño de la figura en pulgadas (ej. `figsize=(10, 6)`). |
| **`title`** | `str` | Título superior del gráfico. |
| **`xlabel` / `ylabel`** | `str` | Etiquetas personalizadas para los ejes X e Y. |
| **`grid`** | `bool` (`True` / `False`) | Activa o desactiva la cuadrícula de fondo. |
| **`legend`** | `bool` o `'reverse'` | Muestra u oculta la leyenda (por defecto `True`). |
| **`rot`** | `int` o `float` (grados) | Ángulo de rotación de las etiquetas de los ejes (ej. `rot=0` deja los textos horizontales). |
| **`color`** | `str`, `list` o `dict` | Color de las líneas/barras (ej. `'skyblue'`, `'#ff5733'`, o una lista por columna). |
| **`alpha`** | `float` (`0.0` a `1.0`) | Nivel de transparencia (muy útil en `'scatter'` cuando hay muchos puntos superpuestos, ej. `alpha=0.1`). |
| **`s`** | `float` o columna (`Series`) | *(Solo en `'scatter'`)* Tamaño de los puntos; puede depender de otra columna numérica. |
| **`c`** | `str` o columna (`Series`) | *(Solo en `'scatter'`)* Color de los puntos según el valor de una tercera columna numérica. |
| **`cmap`** | `str` (ej. `'jet'`, `'viridis'`) | Mapa de colores (*colormap*) usado junto con el argumento `c`. |
| **`colorbar`** | `bool` | Muestra la barra de escala de colores al costado cuando se usa `c` y `cmap`. |
| **`bins`** | `int` o `list` | *(Solo en `'hist'`)* Cantidad de barras/intervalos del histograma. |
| **`subplots`** | `bool` | Si es `True`, dibuja cada columna en un subgráfico separado en lugar de superponerlas. |
| **`layout`** | `tuple` `(filas, columnas)` | Distribución de la grilla cuando `subplots=True` (ej. `layout=(2, 3)`). |
| **`sharex` / `sharey`** | `bool` | Hace que los subgráficos compartan la misma escala en el eje X o Y. |
| **`xlim` / `ylim`** | `tuple` `(min, max)` | Fija manualmente el rango mínimo y máximo visible en cada eje (ej. `ylim=(0, 100)`). |
| **`logx` / `logy` / `loglog`** | `bool` | Aplica escala logarítmica al eje X, al eje Y o a ambos. |
| **`ax`** | Objeto `matplotlib.axes.Axes` | Dibuja el gráfico dentro de un eje/figura de Matplotlib ya existente. |

---

