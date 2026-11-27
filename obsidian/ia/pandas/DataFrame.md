Un DataFrame es una estructura de datos bidimensional de Pandas que permite almacenar y manipular información organizada en filas y columnas, similar a una tabla de Excel o una base de datos.

## Crear un DataFrame

1. Podemos crear un DataFrame pasando un diccionario de Series:

<%
people_dict = {
    "weight": pd.Series([68, 83, 112], index=["alice", "bob", "charles"]),
    "birthyear": pd.Series([1984, 1985, 1992], index=["bob", "alice", "charles"], name="year"),
    "children": pd.Series([0, 3], index=["charles", "bob"]),
    "hobby": pd.Series(["Biking", "Dancing"], index=["alice", "bob"]),
}

people = pd.DataFrame(people_dict)
%>

--- 
2. Podemos sobreescribir columnas y filas:

<%
d2 = pd.DataFrame(
        people_dict,
        columns=["birthyear", "weight", "height"],
        index=["bob", "alice", "eugene"]
     )
%>

Output:
```
        birthyear  weight height
bob        1984.0    83.0    NaN
alice      1985.0    68.0    NaN
eugene        NaN     NaN    NaN
```

---

3. Otra forma es definir los valores primero y despues crear las columnas y filas:

<%
values = [
            [1985, np.nan, "Biking",   68],
            [1984, 3,      "Dancing",  83],
            [1992, 0,      np.nan,    112]
         ]
d3 = pd.DataFrame(
        values,
        columns=["birthyear", "children", "hobby", "weight"],
        index=["alice", "bob", "charles"]
     )
%>

Output:
```
         birthyear  children    hobby  weight
alice         1985       NaN   Biking      68
bob           1984       3.0  Dancing      83
charles       1992       0.0      NaN     112
```

---

4. Es posible crear un DataFrame con un diccionario de diccionarios:

<%
people = pd.DataFrame({
    "birthyear": {"alice": 1985, "bob": 1984, "charles": 1992},
    "hobby": {"alice": "Biking", "bob": "Dancing"},
    "weight": {"alice": 68, "bob": 83, "charles": 112},
    "children": {"bob": 3, "charles": 0}
})
%>

Output:
```
         birthyear    hobby  weight  children
alice         1985   Biking      68       NaN
bob           1984  Dancing      83       3.0
charles       1992      NaN     112       0.0
```

---

## Acceder a los datos de los DataFrame

### Seleccionar una columna

<% df["Nombre"] %>

Devuelve una Series

### Seleccionar varias columnas

<% df[["Nombre", "Edad"]] %>

Devuelve otro DataFrame

### Seleccionar una fila por posición

<% df.iloc[0] %>

Devuelve la primera fila.

### Seleccionar una fila por etiqueta del índice

<% df.loc["nombre del indice"] %>

Devuelve la fila cuyo índice es x.

### Seleccionar una celda especifica

1. Por indice
<% df.iloc[0,0] %>

Devuelve la fila 0 columna 0

2. Por nombre del indice

<% df.loc["alice", "birthyear"] %>

Devuelve el valor en la columna "birthyear" fila "alice".

3. Por expresiones booleanas

<% people[people["birthyear"] < 1990] %>

### Agregar una columna 

<% df["Mayor_edad"] = df["Edad"] >= 18 %>

Crea una columna a partir de los datos de la columna "Edad". Si el valor de "Edad" es mayor igual a 18 entonces en la fila de la columna "Mayor_edad" es True.

<% people["pets"] = pd.Series({"bob": 0, "charles": 5, "eugene": 1}) %>

Podemos crear una columna de esta manera tambien. Tiene que tener igual cantidad de filas que en el DataFrame, y si no, se llenan con NaN

<% people.insert(1, "height", [172,180,190]) %>

Tambien podemos usar .insert(), que sirve para añadir la columna en un indice indicado, en este caso, el 1.

### Eliminar una columna

<% df = df.drop(columns=["Ciudad", "Edad"]) %>

Elimina las columnas "Ciudad" y "Edad" devolviendolas, sin modificar el DataFrame original

```python
df.dropna(subset="nombre de la columna")
```

dropna significa drop not available. Elimina las filas donde la columna es igual a "nombre de la columna"

<% del df["Ciudad"] %>

Elimina la columna ciudad sin devolverla



## Multi-indexing

Podemos tener mas de un indice. Por ejemplo podemos tener un indice "Argentina" y dos indices dentro de ese indice "Mar del plata" y "Buenos aires".

Ejemplo:

<%
d5 = pd.DataFrame(
  {
    ("public", "birthyear"):
        {("Paris","alice"): 1985, ("Paris","bob"): 1984, ("London","charles"): 1992},
    ("public", "hobby"):
        {("Paris","alice"): "Biking", ("Paris","bob"): "Dancing"},
    ("private", "weight"):
        {("Paris","alice"): 68, ("Paris","bob"): 83, ("London","charles"): 112},
    ("private", "children"):
        {("Paris", "alice"): np.nan, ("Paris","bob"): 3, ("London","charles"): 0}
  }
)
%>

Output:

```
                  public          |private         
               birthyear    hobby | weight children
Paris  alice        1985   Biking |     68      NaN
       bob          1984  Dancing |     83      3.0
London charles      1992      NaN |    112      0.0
```

Para acceder a las columnas de public hacemos:

<% d5["public"] %>

y para acceder a la columna hobby:
<% d5["public", "hobby"] %>


### Eliminar un nivel de columna o indice

Los niveles se cuentan de afuera a adentro. Para eliminar un nivel:

<% d5.columns = d5.columns.droplevel(level= 0) %>


## Transposing: invertir columnas e indices

Transponer significa cambiar las columnas por los indices, y viceversa.

<% d6 = d5.T %>

## .info()

es un método muy común que sirve para mostrar un resumen o detalles estructurados sobre un objeto, conjunto de datos o entorno.

```python
df.info()
```

Muestra la siguiente información:
- **Número de filas y columnas** (RangeIndex)
- **Nombre y tipo de dato** de cada columna (`int64`, `float64`, `object`, etc.).
- **Cantidad de valores no nulos** (_non-null_) por columna, lo que ayuda a detectar datos faltantes.
- **Memoria total** que ocupa el DataFrame en la RAM.

Ejemplo de output:

```
<class 'pandas.DataFrame'>
RangeIndex: 20640 entries, 0 to 20639
Data columns (total 10 columns):
 #   Column              Non-Null Count  Dtype  
---  ------              --------------  -----  
 0   longitude           20640 non-null  float64
 1   latitude            20640 non-null  float64
 2   housing_median_age  20640 non-null  float64
 3   total_rooms         20640 non-null  float64
 4   total_bedrooms      20433 non-null  float64
 5   population          20640 non-null  float64
 6   households          20640 non-null  float64
 7   median_income       20640 non-null  float64
 8   median_house_value  20640 non-null  float64
 9   ocean_proximity     20640 non-null  str    
dtypes: float64(9), str(1)
memory usage: 1.6 MB
```


## .values

- **Qué hace:** Devuelve los elementos de la Serie o del DataFrame como un array de NumPy (`numpy.ndarray`) sin los índices de Pandas.

- **Tipo de objeto que retorna:** `numpy.ndarray`.


 **Ejemplo:** 
 
```python
s = pd.Series([10, 20, 10, 30])
s.values 
# Output: array([10, 20, 10, 30])
```

## .value_counts()

- **Qué hace:** Cuenta la **frecuencia** de aparición de cada valor único en una Serie y los ordena de mayor a menor por defecto.

- **Tipo de objeto que retorna:** Una nueva `pd.Series` donde los valores únicos son el índice y las repeticiones son los datos.

ejemplo:

```python
s = pd.Series([10, 20, 10, 30]) s.value_counts() 
# Output: # 10 2 # 20 1 # 30 1 
# Name: count, dtype: int64
```

--- 

## .median()

Calcula el valor medio (mediana) de los valores de una columna.

```python
df["nombre de la columna"].median()
```

---

## .fillna()

Rellena los valores vacíos por un valor que va en el entre parentesis.

```python
df["nombre de la columna"].fillna("valor x")
```


## `df.describe()`

Método de Pandas que genera un **resumen estadístico descriptivo** de un `DataFrame` o `Series`. Es el paso estándar inicial en todo Análisis Exploratorio de Datos (EDA) para diagnosticar escalas, dispersión, valores faltantes y posibles *outliers*.

> [!info] Comportamiento por defecto
> Analiza **únicamente columnas numéricas** (`int`, `float`) y **excluye automáticamente los valores nulos** (`NaN`) del cálculo.

---

### Métricas devueltas

#### 1. Para variables numéricas (por defecto)

| Fila        | Significado                       | Utilidad en EDA                                                          |
| :---------- | :-------------------------------- | :----------------------------------------------------------------------- |
| **`count`** | Cantidad de valores **no nulos**. | Si es menor al total de filas (`len(df)`), hay datos faltantes (`NaN`).  |
| **`mean`**  | Media aritmética (promedio).      | Sensible a valores extremos (*outliers*).                                |
| **`std`**   | Desviación estándar.              | Mide qué tan dispersos están los datos respecto a la media.              |
| **`min`**   | Valor mínimo registrado.          | Detecta errores de carga (ej. edades negativas o ceros imposibles).      |
| **`25%`**   | Primer cuartil ($Q_1$).           | El 25% de los datos son $\le$ a este valor.                              |
| **`50%`**   | Mediana ($Q_2$).                  | Valor central. Si difiere mucho de `mean`, la distribución está sesgada. |
| **`75%`**   | Tercer cuartil ($Q_3$).           | El 75% de los datos son $\le$ a este valor.                              |
| **`max`**   | Valor máximo registrado.          | Detecta *outliers* superiores o errores de escala.                       |

#### 2. Para variables categóricas / texto (`object`, `category`, `bool`)

Se muestran al pasar `include='all'` o `include=['O']`:

| Fila         | Significado                          | Utilidad en EDA                                                  |
| :----------- | :----------------------------------- | :--------------------------------------------------------------- |
| **`unique`** | Cantidad de categorías únicas.       | Detecta alta cardinalidad o columnas constantes (`unique == 1`). |
| **`top`**    | Valor más frecuente (moda).          | Identifica la categoría dominante.                               |
| **`freq`**   | Frecuencia absoluta del valor `top`. | Permite calcular qué porcentaje del total representa la moda.    |

---

### Sintaxis y variantes más usadas

```python
import pandas as pd

# 1. Estándar: solo columnas numéricas
df.describe()

# 2. Transpuesta: ideal cuando el DataFrame tiene muchas columnas
df.describe().T

# 3. Completo: incluye numéricas, texto, booleanos y fechas
df.describe(include='all')

# 4. Filtrado por tipo de dato
df.describe(include=['object', 'category'])  # Solo categóricas/texto
df.describe(exclude=['number'])              # Todo excepto números

# 5. Percentiles personalizados (ej. deciles o extremos)
df.describe(percentiles=[0.01, 0.05, 0.5, 0.95, 0.99])
```

--- 
## `df.hist()` en Pandas

Método de Pandas (basado en Matplotlib) que genera **histogramas** de forma rápida para visualizar la **distribución de frecuencias** de las variables numéricas de un `DataFrame` o `Series`.

> [!info] Comportamiento por defecto
> Toma **únicamente columnas numéricas**, ignora los valores nulos (`NaN`), divide los valores en **10 intervalos o barras (`bins=10`)** y dibuja una grilla automática con un gráfico por cada variable.

---

### ¿Para qué sirve en EDA?

Mientras que `df.describe()` en Pandas te da los números fríos, `.hist()` te permite ver de un vistazo la **forma real de los datos**:

- **Simetría vs. Sesgo:** Detectar si los datos siguen una campana normal o si tienen cola hacia la derecha/izquierda (*skewness*).
- **Modalidad:** Ver si hay un solo pico (unimodal) o varios grupos mezclados (bimodal/multimodal).
- **Outliers y brechas:** Identificar barras aisladas en los extremos o rangos vacíos.
- **Discretización / Valores repetidos:** Detectar variables con pocos valores enteros (ej. escalas del 1 al 5) o valores centinela (ej. muchos `0` o `999`).

---

### Parámetros principales

| Parámetro               | Por defecto    | Significado y utilidad                                                                                  |
| :---------------------- | :------------- | :------------------------------------------------------------------------------------------------------ |
| **`column`**            | `None` (todas) | String o lista de columnas específicas a graficar (ej. `column=['edad', 'salario']`).                   |
| **`bins`**              | `10`           | Cantidad de barras/intervalos. Subirlo (ej. `30` o `50`) muestra más detalle; bajarlo suaviza el ruido. |
| **`figsize`**           | `None`         | Tupla `(ancho, alto)` en pulgadas (ej. `(12, 8)`) para evitar que los gráficos salgan apretados.        |
| **`by`**                | `None`         | Agrupa y genera histogramas separados según una columna categórica (ej. `by='genero'`).                 |
| **`grid`**              | `True`         | Muestra u oculta la cuadrícula de fondo (`grid=False` deja un diseño más limpio).                       |
| **`layout`**            | `None`         | Tupla `(filas, columnas)` para controlar cómo se ordena la grilla de subgráficos.                       |
| **`sharex` / `sharey`** | `False`        | Si es `True`, fuerza la misma escala en los ejes X o Y para comparar distribuciones entre sí.           |
| **`density`**           | `False`        | Si es `True`, normaliza el eje Y para mostrar densidad de probabilidad en lugar de conteos absolutos.   |

---

### Sintaxis y variantes más usadas

```python
import pandas as pd
import matplotlib.pyplot as plt

# 1. Estándar: todas las columnas numéricas (suele verse chico sin figsize)
df.hist()

# 2. Forma recomendada en notebooks (tamaño legible, más detalle y sin grilla)
df.hist(bins=30, figsize=(14, 10), grid=False, edgecolor='black')
plt.tight_layout()  # Evita que se superpongan los títulos de los ejes
plt.show()

# 3. Graficar solo un subconjunto de columnas
df.hist(column=['edad', 'ingresos'], bins=20, figsize=(10, 4))

# 4. Comparar una variable dividida por categorías
df.hist(column='precio', by='categoria', bins=15, figsize=(12, 6), sharex=True)

# 5. En una sola Series (columna individual)
df['edad'].hist(bins=25, color='steelblue', edgecolor='white')
```

---

## `pd.cut()` en Pandas: stratified

Función de Pandas que **discretiza (segmenta) variables numéricas continuas en intervalos o categorías discretas** (*binning*). Es muy útil para agrupar valores en rangos (por ejemplo, edades, precios o niveles de ingreso) o para crear estratos antes de hacer un muestreo estratificado.

> [!info] ¿Qué devuelve?
> Devuelve un objeto de tipo **`Categorical`** (o `Series` categórica) donde cada valor numérico original es reemplazado por el intervalo o la etiqueta (`label`) al que pertenece.

---

### Parámetros principales

| Parámetro | Por defecto | Significado y utilidad |
| :--- | :--- | :--- |
| **`x`** | *(obligatorio)* | Array 1D o `Series` de Pandas con los datos numéricos a segmentar. |
| **`bins`** | *(obligatorio)* | Puede ser un **entero** (cantidad de intervalos de igual ancho) o una **lista de bordes** (ej. `[0, 18, 65, 100]`). |
| **`labels`** | `None` | Lista con los nombres/etiquetas para cada intervalo (debe tener longitud `len(bins) - 1`). Si es `False`, devuelve índices enteros (`0, 1, 2...`). |
| **`right`** | `True` | Indica si el borde derecho está incluido: `(a, b]` cuando es `True`, o `[a, b)` cuando es `False`. |
| **`include_lowest`** | `False` | Si es `True`, el primer intervalo incluye también el borde izquierdo mínimo (`[a, b]`). |
| **`duplicates`** | `'raise'` | Qué hacer si los bordes en `bins` no son únicos (`'raise'` lanza error, `'drop'` elimina duplicados). |

---

### Ejemplos de uso

#### 1. Con bordes personalizados (`bins` + `labels`) — *Uso típico en ML*
Segmentar una variable continua en 5 categorías definidas manualmente usando `np.inf` para el límite superior abierto:

```python
import pandas as pd
import numpy as np

housing_full["income_cat"] = pd.cut(
    housing_full["median_income"],
    bins=[0., 1.5, 3.0, 4.5, 6., np.inf],
    labels=[1, 2, 3, 4, 5]
)
```

---

## `scatter_matrix()` en Pandas

Función del módulo `pandas.plotting` que dibuja una **cuadrícula de gráficos de dispersión (*scatter plots*) entre todos los pares posibles de atributos numéricos** seleccionados, permitiendo detectar visualmente correlaciones, anomalías y límites artificiales en los datos.

> [!info] ¿Qué muestra la diagonal principal? > Como graficar una variable contra sí misma daría una línea recta inútil, por defecto Pandas dibuja en la diagonal el **histograma** (o curva de densidad `'kde'`) de cada variable individual. 

### Parámetros principales

| **Parámetro**   | **Por defecto** | **Qué hace**                                                                            |
| --------------- | --------------- | --------------------------------------------------------------------------------------- |
| **`frame`**     | _(obligatorio)_ | `DataFrame` con las columnas numéricas a cruzar.                                        |
| **`figsize`**   | `None`          | Tupla `(ancho, alto)` en pulgadas (ej. `(12, 8)`).                                      |
| **`alpha`**     | `0.5`           | Transparencia de los puntos (`0.0` a `1.0`), útil para ver zonas de alta densidad.      |
| **`diagonal`**  | `'hist'`        | Qué dibujar en la diagonal principal: `'hist'` (histograma) o `'kde'` (densidad suave). |
| **`hist_kwds`** | `None`          | Diccionario con argumentos para los histogramas de la diagonal (ej. `{'bins': 50}`).    |
| **`grid`**      | `False`         | Activa o desactiva la cuadrícula en los subgráficos.                                    |

---

### Qué buscar al analizar una `scatter_matrix`

1. **Tendencias diagonales marcadas:** Indican alta correlación lineal (ej. `median_income` vs. `median_house_value` formando una nube ascendente clara).
    
2. **Relaciones curvas (no lineales):** Patrones en U, exponenciales o en L que pasarían desapercibidos mirando solo la tabla de `.corr()`.
    
3. **Anomalías y topes artificiales (_data caps_):** Líneas horizontales o verticales perfectamente rectas en los bordes (ej. acumulación de puntos exactamente en `500,000` o `350,000`), señal de que los datos originales fueron recortados en un máximo fijo y conviene limpiarlos.


---

### Sintaxis y ejemplo de uso

```python
 from pandas.plotting import scatter_matrix
 import matplotlib.pyplot as plt 
 # Seleccionar solo las columnas más prometedoras (evitar poner demasiadas a la vez)
 attributes = [ 
 "median_house_value", 
 "median_income", 
 "total_rooms", 
 "housing_median_age" 
 ] 
 
 scatter_matrix(housing[attributes], figsize=(12, 8))
 plt.show()
```

---


## .select_dtypes()

Método de un `DataFrame` de Pandas que devuelve un **subconjunto del DataFrame filtrando sus columnas según su tipo de dato (`dtype`)** en lugar de hacerlo por nombre.

> Permite separar rápidamente las columnas numéricas de las categóricas/texto antes de aplicar transformaciones matemáticas (como `SimpleImputer(strategy="median")` o escaladores).


```python 
df.select_dtypes(include=None, exclude=None)
```
### Valores más frecuentes para `include` / `exclude`

| **Tipo pasado**                 | **Qué columnas selecciona**                                       |
| ------------------------------- | ----------------------------------------------------------------- |
| **`np.number`**                 | Todas las columnas numéricas (enteros `int` y decimales `float`). |
| **`'int64'`** / **`'float64'`** | Únicamente enteros o únicamente decimales de 64 bits.             |
| **`'object'`**                  | Columnas de texto o tipos mixtos clásicos de Pandas.              |
| **`'string'`**                  | Columnas con el tipo nativo de cadena de texto de Pandas.         |
| **`'category'`**                | Columnas categóricas (como las creadas con `pd.cut()`).           |
| **`'bool'`**                    | Columnas booleanas (`True` / `False`).                            |
|                                 |                                                                   |

## `.to_frame()`: convertir Series en DataFrame

```python
s.to_frame()
```

