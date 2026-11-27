
**`MinMaxScaler`** es un transformador de `scikit-learn` (`sklearn.preprocessing`) que reescala cada característica numérica de forma independiente para que todos sus valores queden dentro de un rango definido, por defecto **`[0, 1]`**.

---

## 1. Fórmula Matemática

Para transformar cada valor $x$ al rango $[0, 1]$:

$$x_{\text{norm}} = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$$

Para un rango arbitrario $[a, b]$ (`feature_range=(a, b)`):

$$x_{\text{scaled}} = a + \frac{(x - x_{\min})(b - a)}{x_{\max} - x_{\min}}$$

---

## 2. Uso en Python (`scikit-learn`)

```python
from sklearn.preprocessing import MinMaxScaler

# 1. Instanciar el escalador (por defecto feature_range=(0, 1))
min_max_scaler = MinMaxScaler(feature_range=(-1, 1))

# 2. Ajustar SOLO con datos de entrenamiento y transformar
X_train_scaled = min_max_scaler.fit_transform(X_train)

# 3. Transformar datos de prueba usando los min/max aprendidos en train
X_test_scaled = min_max_scaler.transform(X_test)
```

### Atributos útiles tras el `.fit()`

- `min_max_scaler.data_min_` → Array con el valor mínimo encontrado por columna.
    
- `min_max_scaler.data_max_` → Array con el valor máximo encontrado por columna.
    
- `min_max_scaler.data_range_` → Array con el rango ($\max - \min$) por columna.
    
- `min_max_scaler.inverse_transform(X_scaled)` → Revierte los datos escalados a su escala original.