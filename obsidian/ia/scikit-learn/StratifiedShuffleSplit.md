
Clase de `sklearn.model_selection` que genera **múltiples divisiones aleatorias estratificadas** (`n_splits`) de un dataset. A diferencia de `train_test_split()` (que corta los datos una sola vez), esta clase permite obtener varias particiones balanceadas para evaluar la estabilidad de un modelo.

> [!info] ¿Cómo funciona?
> Divide la población en subgrupos homogéneos (**estratos**) según una columna categórica `y`, y extrae el mismo porcentaje (`test_size`) de cada estrato por separado, garantizando que tanto `train` como `test` mantengan exactamente las mismas proporciones que el dataset original.

---

## Parámetros del constructor

| Parámetro | Por defecto | Significado y utilidad |
| :--- | :--- | :--- |
| **`n_splits`** | `10` | Cantidad de pares `(train, test)` distintos que va a generar el objeto. |
| **`test_size`** | `0.1` (10%) | Proporción (`0.0` a `1.0`) o cantidad absoluta de filas destinadas a `test` en cada split. |
| **`train_size`** | `None` | Complemento automático de `test_size` (ej. si `test_size=0.2`, `train_size` es `0.8`). |
| **`random_state`** | `None` | Semilla entera (ej. `42`) para que las mezclas aleatorias sean reproducibles. |

---

