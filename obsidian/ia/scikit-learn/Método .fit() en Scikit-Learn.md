
Método fundamental de la API de Scikit-Learn presente tanto en **transformadores** (ej. `SimpleImputer`, escaladores) como en **estimadores/modelos** (ej. `LinearRegression`, `RandomForestRegressor`). Su función es **aprender los parámetros internos a partir de los datos de entrenamiento**.

> [!important] Regla de oro: Solo sobre el `train set`

> `.fit()` debe ejecutarse **únicamente sobre los datos de entrenamiento**. Ejecutar `.fit()` sobre el `test set` provoca fuga de datos (*data leakage*), invalidando la evaluación del modelo.

--- 

## ¿Qué hace según el tipo de objeto? 

| Tipo de objeto en Scikit-Learn                         | Qué hace `.fit(X, y)`                                                                                | Qué produce / guarda                                                                |
| :----------------------------------------------------- | :--------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------- |
| **Transformador** *(ej. `SimpleImputer`)*              | Calcula estadísticas de los datos (medianas, medias, mínimos/máximos). **No modifica `X` todavía.**  | Guarda lo aprendido en atributos terminados en guion bajo (`_` como `statistics_`). |
| **Modelo supervisado** *(ej. regresor o clasificador)* | Ajusta los pesos internos del algoritmo comparando las entradas `X` contra las etiquetas reales `y`. | Guarda los coeficientes o reglas del modelo entrenado (ej. `coef_`, `intercept_`).  |

## Relación con `.transform()` y `.fit_transform()`

En los **transformadores** de preprocesamiento, `.fit()` suele ir acompañado de `.transform()`:

1. **`.fit(X)`**: Aprende y guarda los parámetros (ej. calcula la mediana).
2. **`.transform(X)`**: Aplica la transformación usando lo que aprendió en `.fit()` (ej. rellena los `NaN`).
3. **`.fit_transform(X)`**: Atajo optimizado que hace ambos pasos en una sola llamada sobre el **set de entrenamiento**.

```python 
# En el set de entrenamiento (aprende y transforma): 
X_train = imputer.fit_transform(housing_num) 
# En el set de prueba o datos nuevos (SOLO transforma usando lo ya aprendido):
X_test = imputer.transform(housing_test_num)
```