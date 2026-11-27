
Función del módulo `sklearn.model_selection` que divide arreglos o `DataFrames` en subconjuntos aleatorios de **entrenamiento (`train`)** y **prueba (`test`)** en una sola línea.

> [!info] ¿Por qué separar `train` y `test`?
> Para evaluar qué tan bien generaliza un modelo con datos nuevos que nunca vio durante el entrenamiento y evitar el **Data Snooping Bias** (contaminar decisiones mirando los datos de prueba).

---

## Parámetros principales

| Parámetro | Por defecto | Significado y utilidad |
| :--- | :--- | :--- |
| **`*arrays`** | *(obligatorio)* | Uno o más datasets con la **misma cantidad de filas** (ej. `df`, o `X` e `y` por separado). |
| **`test_size`** | `0.25` (25%) | Proporción (`0.0` a `1.0`) o cantidad entera de filas destinadas al conjunto de prueba (ej. `0.2` = 20%). |
| **`train_size`** | `None` | Complemento automático de `test_size` (ej. si `test_size=0.2`, `train_size` es `0.8`). |
| **`random_state`** | `None` | Semilla entera (ej. `42`) para que la mezcla aleatoria sea **reproducible** en cada ejecución. |
| **`shuffle`** | `True` | Mezcla las filas antes de cortar. Poner en `False` solo para series temporales ordenadas por fecha. |
| **`stratify`** | `None` | Mantiene la **misma proporción de clases/categorías** tanto en `train` como en `test` (muestreo estratificado). |

---

## Casos de uso más frecuentes

### 1. Dividir un solo `DataFrame` completo
Devuelve **2** tablas (`train_set` y `test_set`):

```python
from sklearn.model_selection import train_test_split

train_set, test_set = train_test_split(
    housing_full,
    test_size=0.2,
    random_state=42
)
```