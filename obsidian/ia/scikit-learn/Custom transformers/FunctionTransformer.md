
**`FunctionTransformer`** (`sklearn.preprocessing`) permite convertir cualquier función de Python o NumPy en un transformador compatible con Scikit-Learn (`.fit()`, `.transform()`, `.fit_transform()` y `Pipeline`).

> [!info] Cuándo usarlo
> Úsalo exclusivamente para transformaciones **sin entrenamiento (*stateless*)**, es decir, operaciones matemáticas o de limpieza que **no necesitan aprender parámetros** de `X_train` durante `.fit()` (como logaritmos, raíces, ratios entre columnas o distancias a puntos fijos).

---

## 1. Sintaxis y Parámetros Principales

```python
from sklearn.preprocessing import FunctionTransformer

transformer = FunctionTransformer(
    func,                  # Función a aplicar sobre X
    inverse_func=None,     # (Opcional) Función inversa para .inverse_transform()
    kw_args=None           # (Opcional) Diccionario con argumentos extra para func
)
```