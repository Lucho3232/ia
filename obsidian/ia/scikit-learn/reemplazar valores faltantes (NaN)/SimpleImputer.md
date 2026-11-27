
Clase de `sklearn.impute` encargada de **reemplazar valores faltantes (`NaN`)** en un dataset utilizando una estrategia estadística simple (como la mediana, el promedio o la moda) calculada a partir de los datos de entrenamiento.

importar:
```python
from sklearn.impute import SimpleImputer
```

> [!info] ¿Por qué usarlo en lugar de `.fillna()` de Pandas?
> `SimpleImputer` **memoriza los valores calculados** en su atributo `.statistics_`. Esto permite reutilizar exactamente los mismos valores de relleno en el `test set` y en datos nuevos en producción (evitando *data leakage*), además de encajar directamente dentro de un `Pipeline` de Scikit-Learn.

---

## Parámetros principales

| Parámetro | Por defecto | Significado y opciones |
| :--- | :--- | :--- |
| **`missing_values`** | `np.nan` | Qué valor debe considerarse como "dato faltante" para ser reemplazado. |
| **`strategy`** | `'mean'` | Regla de reemplazo: `'mean'` (promedio), `'median'` (mediana), `'most_frequent'` (moda, sirve para texto) o `'constant'` (valor fijo). |
| **`fill_value`** | `None` | Valor específico a insertar cuando se elige `strategy='constant'` (ej. `0` o `'Desconocido'`). |

---

## Flujo de uso paso a paso

```python
import numpy as np
from sklearn.impute import SimpleImputer

# 1. Instanciar el imputador eligiendo la estrategia
imputer = SimpleImputer(strategy="median")

# 2. Aprender las medianas de cada columna numérica del train set
imputer.fit(housing_num)

# 3. Inspeccionar los valores aprendidos (termina en guion bajo "_")
print(imputer.statistics_)

# 4. Aplicar el reemplazo sobre los datos (devuelve un array de NumPy)
X = imputer.transform(housing_num)
```


---

## Alternativas avanzadas en `sklearn.impute` (solo numéricas)

A diferencia de `SimpleImputer` (que mira cada columna de forma aislada), estos imputadores usan **todas las demás columnas disponibles** para estimar los valores faltantes con mayor precisión, aunque son mucho más lentos:

| Imputador | Cómo calcula el relleno | Cuándo usarlo y requisitos |
| :--- | :--- | :--- |
| **`KNNImputer`** | Busca los **$k$ vecinos (filas) más parecidos** según el resto de las columnas y promedia sus valores. | Datasets chicos o medianos. **Requiere escalar los datos antes** (ej. `StandardScaler`) para que las distancias no se distorsionen. |
| **`IterativeImputer`** | Entrena un modelo de regresión para predecir la columna faltante usando las demás, y refina el resultado en varias iteraciones. | Cuando hay fuerte correlación entre variables y se busca máxima precisión. Requiere importar `from sklearn.experimental import enable_iterative_imputer`. |

```python
# Ejemplo rápido de KNNImputer
from sklearn.impute import KNNImputer

knn_imputer = KNNImputer(n_neighbors=5)
X_imputed = knn_imputer.fit_transform(housing_num)
```