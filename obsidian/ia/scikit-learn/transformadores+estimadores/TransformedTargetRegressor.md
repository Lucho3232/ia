**`TransformedTargetRegressor`** (`sklearn.compose`) es un meta-estimador que envuelve un modelo de regresión y aplica una transformación a la **variable objetivo ($y$)** antes de entrenar, revirtiendo automáticamente dicha transformación al realizar predicciones (`.predict()`).

---

## 1. ¿Por qué se importa desde `sklearn.compose`?

* **`sklearn.compose`** agrupa herramientas que **combinan o envuelven** múltiples estimadores y transformadores en una única unidad (junto con `ColumnTransformer`).
* A diferencia de los transformadores simples (`sklearn.preprocessing`), `TransformedTargetRegressor` coordina el flujo completo entre el preprocesamiento de la salida ($y$) y el modelo predictivo (`regressor`).

---

## 2. Flujo Interno (`fit` y `predict`)

1. **Durante `.fit(X, y)`:**
   * Aplica la transformación sobre $y$ (ej. `StandardScaler` o `np.log`) obteniendo $y_{\text{trans}}$.
   * Entrena el regresor interno usando $(X, y_{\text{trans}})$.
2. **Durante `.predict(X)`:**
   * El regresor interno predice $\hat{y}_{\text{trans}}$ (en la escala transformada).
   * Aplica automáticamente la transformación inversa para devolver $\hat{y}$ en la **escala original** (ej. dólares, metros, unidades reales).

---

## 3. Formas de Uso en Python (`scikit-learn`)

### Opción A: Usando un transformador de Scikit-Learn (`transformer`)
El transformador ya incluye los métodos `.transform()` e `.inverse_transform()`.

```python
from sklearn.compose import TransformedTargetRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler

model = TransformedTargetRegressor(
    regressor=LinearRegression(),
    transformer=StandardScaler()
)

model.fit(X_train, y_train)
predictions = model.predict(X_test)  # Devuelve valores en la escala original de y
```