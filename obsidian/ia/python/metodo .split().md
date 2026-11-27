El objeto instanciado no divide los datos por sí solo; para ejecutar las divisiones se llama a su método **`.split(X, y)`**:

- **`X`**: El dataset completo (solo se usa para saber cuántas filas hay, `len(X)`).
- **`y`**: La columna o serie categórica con las etiquetas de los estratos (ej. `housing_full["income_cat"]`) sobre la cual se calcularán las proporciones.
- **Qué devuelve:** Un **generador (iterador)** que en cada iteración entrega una tupla de dos arrays de NumPy: `(train_index, test_index)` con los **números de posición (índices enteros)** de las filas, **no los DataFrames ya cortados**.

---

## Ejemplo completo de uso

```python
from sklearn.model_selection import StratifiedShuffleSplit

# 1. Configurar el generador de 10 divisiones estratificadas (80% train / 20% test)
splitter = StratifiedShuffleSplit(n_splits=10, test_size=0.2, random_state=42)

# 2. Iterar desempaquetando los índices de train y test en cada vuelta
strat_splits = []
for train_index, test_index in splitter.split(housing_full, housing_full["income_cat"]):
    strat_train_set_n = housing_full.iloc[train_index]
    strat_test_set_n = housing_full.iloc[test_index]
    strat_splits.append([strat_train_set_n, strat_test_set_n])

# 3. Usar la primera división generada
strat_train_set, strat_test_set = strat_splits[0]
```