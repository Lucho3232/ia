
Técnica para estimar qué tan bien **generaliza** un modelo a datos nuevos usando solo el set de entrenamiento, sin tocar el Test set.

> [!question] Problema que resuelve Medir el error sobre los mismos datos con los que se entrenó engaña: un DecisionTreeRegressor sin límite saca error 0 en train porque memoriza (Overfitting). Un único split train/validación ayuda, pero el resultado depende de qué muestras te tocaron.

---

## 1. Dónde encaja en el flujo

1. Separar un **test set** y no tocarlo hasta el final → Train-Test Split
2. Sobre el train, usar **k-fold CV** para comparar modelos y elegir hiperparámetros (ej. `max_depth`) → GridSearchCV
3. Reentrenar el modelo elegido con **todo** el train
4. Evaluar **una sola vez** en el test set

> [!tip] Validación vs test La validación son los parciales de práctica (se usa muchas veces para decidir). El test es el examen final (se usa una sola vez para reportar el error real).

---

## 2. Cómo funciona

Se divide el train en $k$ partes iguales que no se superponen (_folds_). Con `cv=10`:

1. **Itera $k$ veces.** En cada vuelta entrena desde cero con $k-1$ folds (90% de los datos) y valida con el fold restante (10%).
2. **Rota el fold de validación.** Cada fold actúa exactamente una vez como validación.
3. **Devuelve $k$ puntajes**, uno por vuelta. Con `.mean()` se mide el rendimiento promedio y con `.std()` la estabilidad.

Ejemplo con $k=5$ (en cada fila, `V` es el fold de validación y `T` los de entrenamiento):

|Iteración|Fold 1|Fold 2|Fold 3|Fold 4|Fold 5|
|---|---|---|---|---|---|
|1|V|T|T|T|T|
|2|T|V|T|T|T|
|3|T|T|V|T|T|
|4|T|T|T|V|T|
|5|T|T|T|T|V|

Error final:

$$\text{error}_{CV} = \frac{1}{k}\sum_{i=1}^{k} \text{error}_i$$

> [!warning] Costo Entrena el modelo $k$ veces, así que tarda $k$ veces más. Con $k=5$ o $k=10$ suele ser un buen equilibrio.

---

## 3. Implementación con `cross_val_score`

```python
import pandas as pd
from sklearn.model_selection import cross_val_score

tree_rmses = -cross_val_score(
    tree_reg,
    housing,
    housing_labels,
    scoring="neg_root_mean_squared_error",
    cv=10,
)

pd.Series(tree_rmses).describe()
```

**Parámetros clave**

- `estimator` (`tree_reg`): puede ser un modelo o un `Pipeline` completo. Con un `Pipeline`, el preprocesamiento se ajusta solo con los $k-1$ folds de entrenamiento en cada vuelta, así que no hay Data leakage.
- `cv=10`: cantidad de folds.
- `scoring="neg_root_mean_squared_error"`: métrica aplicada en cada fold.

---

## 4. ¿Por qué el signo negativo (`-cross_val_score`)?

- **Convención de Scikit-Learn:** sus herramientas asumen que _mayor valor = mejor modelo_ (como $R^2$ o accuracy).
- **El problema con RMSE:** es una función de costo, y ahí _menor valor = mejor modelo_ (un error de $20.000 es mejor que uno de $70.000).
- **Solución:** sklearn devuelve el RMSE multiplicado por $-1$ (así $-20.000 > -70.000$ y se conserva la regla de "más grande es mejor").
- Al poner `-` delante de `cross_val_score(...)` se invierte de nuevo y se leen los errores en dólares positivos.

---

## 5. Variantes y detalles que importan

### `shuffle` y `KFold` explícito

Con `cv=10` en regresión, sklearn usa `KFold` **sin mezclar** los datos. Si el dataset viene ordenado (por fecha, por precio, etc.), los folds salen sesgados. Para controlarlo:

```python
from sklearn.model_selection import KFold, cross_val_score

kf = KFold(n_splits=10, shuffle=True, random_state=42)
tree_rmses = -cross_val_score(
    tree_reg, housing, housing_labels,
    scoring="neg_root_mean_squared_error", cv=kf,
)
```

### `StratifiedKFold`

En **clasificación**, mantiene la proporción de clases en cada fold. Es lo que sklearn usa por defecto cuando el estimador es un clasificador y pasás `cv` como entero. Importa sobre todo con clases desbalanceadas.

### `cross_validate` vs `cross_val_score`

- `cross_val_score`: devuelve una sola métrica por fold.
- `cross_validate`: devuelve varias métricas, tiempos de entrenamiento y, si se pide, el error en train de cada fold.

```python
from sklearn.model_selection import cross_validate

res = cross_validate(
    tree_reg, housing, housing_labels, cv=10,
    scoring=["neg_root_mean_squared_error", "neg_mean_absolute_error"],
    return_train_score=True,
)
```

### Relación con `GridSearchCV`

GridSearchCV aplica CV por cada combinación de hiperparámetros y se queda con la mejor. Es la misma idea, automatizada.

---

## 6. Interpretación: overfitting vs underfitting

Comparar el error en entrenamiento contra el error promedio de CV da el diagnóstico.

> [!note] Origen de los números Valores aproximados del ejemplo de Géron (cap. 2, dataset de California housing), con RMSE en dólares.

|Modelo|Error en train|Error en CV|Diagnóstico|
|---|---|---|---|
|`DecisionTreeRegressor` (sin límite)|0.0|Muy alto (~66.868)|**Overfitting severo:** memorizó train, no generaliza|
|`LinearRegression`|Alto (~68.628)|Similar al de train (~69.000)|**Underfitting:** modelo demasiado simple|
|`RandomForestRegressor`|Bajo|Mucho menor que los anteriores|**Buena generalización:** captura patrones no lineales sin memorizar ruido|

**Regla rápida**

- Train bajo y CV alto → overfitting
- Train alto y CV alto (parecidos) → underfitting
- Train bajo y CV bajo (parecidos) → buen punto

