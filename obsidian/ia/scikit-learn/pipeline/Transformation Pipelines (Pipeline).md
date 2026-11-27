
La clase **`Pipeline`** (`sklearn.pipeline`) permite encadenar una secuencia ordenada de pasos de transformación de datos (y opcionalmente un estimador final) en un único objeto coherente, asegurando que se ejecuten siempre en el orden exacto y evitando el *data leakage*.

---

## 1. Sintaxis y Reglas de Construcción

El constructor recibe una **lista de tuplas de 2 elementos**: `(nombre, estimador)`.

```python
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

num_pipeline = Pipeline([
    ("impute", SimpleImputer(strategy="median")),
    ("standardize", StandardScaler()),
])
```

### Reglas para los nombres (`"impute"`, `"standardize"`)

1. Deben ser **únicos** dentro del mismo pipeline.
    
2. **No pueden contener doble guion bajo (`__`)**, ya que Scikit-Learn reserva `__` para referenciar hiperparámetros internos durante el ajuste de modelos (ej. `impute__strategy="mean"`).
### Reglas para los estimadores

- **Pasos intermedios:** Deben ser obligatoriamente **transformadores** (es decir, implementar `.fit()` y `.transform()`, o `.fit_transform()`), ya que la salida de cada paso alimenta la entrada del siguiente.
    
- **Último paso:** Puede ser **cualquier estimador**:
    
    - **Otro transformador:** El `Pipeline` completo actúa como un transformador (expone `.fit_transform()` y `.transform()`).
        
    - **Un predictor (modelo):** El `Pipeline` completo actúa como un modelo predictivo (expone `.fit(X, y)` y `.predict(X)`).


## 3. Atajos e Inspección del Pipeline

- **`make_pipeline(...)`:** Alternativa de `sklearn.pipeline` que crea el pipeline sin tener que inventar nombres manualmente (asigna automáticamente el nombre de cada clase en minúsculas).

```python
   from sklearn.pipeline import make_pipeline
  
  num_pipeline = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())    # Nombres generados: 'simpleimputer' y 'standardscaler'
```

- **Acceso a pasos internos:**
- `num_pipeline.steps` → Lista de tuplas `(nombre, estimador)`.
   
- `num_pipeline["impute"]` o `num_pipeline.named_steps["impute"]` → Accede directamente a un paso por su nombre.
   
- `num_pipeline[:-1]` → Devuelve un sub-pipeline con todos los pasos excepto el último (útil para extraer solo el preprocesamiento).


## 4. Ventajas Clave

- **Prevención de _Data Leakage_:** Al pasar un `Pipeline` a `cross_val_score()`, `GridSearchCV()` o `RandomizedSearchCV()`, el preprocesamiento se ajusta **aisladamente dentro de cada fold de entrenamiento**.

- **Reproducibilidad y limpieza:** Evita variables intermedias duplicadas para `train`, `val` y `test`, encapsulando todo el flujo en un solo objeto serializable.