
**`ColumnTransformer`** (`sklearn.compose`) permite aplicar distintos transformadores o `Pipeline` en paralelo a diferentes subconjuntos de columnas de un dataset, concatenando horizontalmente todas las salidas en una única matriz de características.

---

## 1. Problema que Resuelve

Los datasets reales combinan columnas heterogéneas (numéricas, categóricas, texto, coordenadas) que requieren tratamientos incompatibles entre sí:
* **Numéricas:** Imputación por mediana/media + escalado (`StandardScaler`).
* **Categóricas:** Imputación por moda + codificación (`OneHotEncoder`).

`ColumnTransformer` evita dividir y reunificar manualmente los DataFrames, integrando todo el preprocesamiento heterogéneo en un único objeto compatible con `Pipeline` y `GridSearchCV`.

---

## 2. Sintaxis y Estructura

Recibe una lista de **tuplas de 3 elementos**: `(nombre, transformador, columnas)`.

```python
import numpy as np
from sklearn.compose import ColumnTransformer, make_column_selector, make_column_transformer
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

num_attribs = ["longitude", "latitude", "housing_median_age", "total_rooms",
               "total_bedrooms", "population", "households", "median_income"]
cat_attribs = ["ocean_proximity"]

num_pipeline = make_pipeline(
    SimpleImputer(strategy="median"),
    StandardScaler()
)

cat_pipeline = make_pipeline(
    SimpleImputer(strategy="most_frequent"),
    OneHotEncoder(handle_unknown="ignore")
)

preprocessing = ColumnTransformer([
    ("num", num_pipeline, num_attribs),
    ("cat", cat_pipeline, cat_attribs),
])

X_train_prepared = preprocessing.fit_transform(X_train)
X_test_prepared = preprocessing.transform(X_test)
```


## 3. Hiperparámetros y Opciones Clave

- **`remainder` (por defecto `"drop"`):** Define qué hacer con las columnas del DataFrame que no fueron listadas en ninguna tupla:
    
    - `"drop"`: Las elimina.
        
    - `"passthrough"`: Las conserva intactas al final de la matriz resultante.
        
    - Un transformador/pipeline (ej. `remainder=num_pipeline`): Aplica ese transformador a todas las columnas restantes.
        
- **Palabras clave en lugar de transformador:** En cualquier tupla se puede pasar `"drop"` para descartar columnas específicas o `"passthrough"` para dejarlas sin cambios.
    
- **`sparse_threshold` (por defecto `0.3`):** Si se mezclan salidas densas y dispersas (_sparse_), devuelve una matriz dispersa cuando la proporción de valores distintos de cero es menor a este umbral; de lo contrario devuelve un array denso de NumPy.


## 4. Atajos Útiles (`make_column_selector` y `make_column_transformer`)

Permiten evitar escribir listas largas de nombres de columnas y asignar nombres de pasos automáticamente:

```python
preprocessing = make_column_transformer(
    (num_pipeline, make_column_selector(dtype_include=np.number)),
    (cat_pipeline, make_column_selector(dtype_include=object)),
)
```

- **`preprocessing.get_feature_names_out()`:** Devuelve los nombres exactos de todas las columnas generadas tras aplicar `.fit()` (incluyendo las columnas expandidas por `OneHotEncoder`).