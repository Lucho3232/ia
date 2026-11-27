
**`StandardScaler`** (`sklearn.preprocessing`) es un método de escalado de características (*feature scaling*) que transforma los datos numéricos para que tengan **media (`0`)** y **desviación estándar (`1`)**.

---
importar:

```python
from sklearn.preprocessing import StandardScaler
```

---

### Atributos útiles tras `.fit()`

- `std_scaler.mean_` → Media ($\mu$) aprendida por cada columna.
    
- `std_scaler.scale_` → Desviación estándar ($\sigma$) aprendida por cada columna.
    
- `std_scaler.inverse_transform(X_scaled)` → Revierte los valores a su escala original.

---

## 1. Fórmula Matemática (Z-score)

Para cada valor $x$ de una columna:

$$z = \frac{x - \mu}{\sigma}$$

1. **Restar la media ($\mu$):** Traslada todos los datos en la recta numérica hasta que su centro de gravedad quede exactamente en **`0`**. La nueva media siempre pasa a ser `0`.
2. **Dividir por la desviación estándar ($\sigma$):** Cambia la unidad de medida a *"cantidad de desviaciones estándar"*. La nueva desviación estándar global de la columna pasa a ser **`1`**.

---

## 2. ¿Qué es la Desviación Estándar ($\sigma$)?

* **Definición:** Mide qué tan dispersos o apretados están los datos alrededor de su promedio ($\mu$).
* **Fórmula:**
  $$\sigma = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2}$$
* **Independencia de la media:** La media indica *dónde está el centro*; la desviación estándar indica *qué tan desparramados están los datos*. Dos grupos con la misma media pueden tener desviaciones estándar totalmente distintas.
* **Propiedad global:** Cuando `StandardScaler` logra que $\sigma = 1$, ese `1` representa la dispersión global de toda la columna combinada (incluyendo los valores cercanos a `0` que reducen el promedio de dispersión), no a un dato individual.

### Regla Empírica (Distribución Normal)
En datos estandarizados ($z$), el valor indica directamente a cuántas desviaciones estándar está un dato respecto al promedio:
* **Entre `-1` y `+1`:** ~68% de los datos (valores habituales).
* **Entre `-2` y `+2`:** ~95% de los datos.
* **Entre `-3` y `+3`:** ~99.7% de los datos.
* **Fuera de $\pm 3$:** Candidatos a **outliers** (valores atípicos o anomalías).

### Estimación Visual Rápida
* **Con números crudos (sin outliers extremos):** $\sigma \approx \frac{\max - \min}{4}$
* **En un histograma:** $\mu \pm \sigma$ coincide con el punto de inflexión donde la caída de la campana deja de empinarse y empieza a suavizarse hacia las colas.

---

## 3. Comportamiento frente a Outliers

A diferencia de `MinMaxScaler`, **`StandardScaler` no encierra los datos en un rango fijo**.

* **Resistencia en datasets grandes:** Si tienes miles de filas y aparece un valor erróneo extremo (ej. `100` en una columna de `0–15`), su impacto se diluye al dividir entre $N$ filas. La media ($\mu$) y la desviación estándar ($\sigma$) apenas se mueven.
* **Resultado:** Los datos normales conservan su separación y distribución alrededor de `0`, mientras que el outlier queda claramente expuesto con un valor alto (ej. `+17` o `+20`).
* *(Nota: Si los outliers son muy frecuentes o el dataset es muy pequeño, distorsionarán $\mu$ y $\sigma$; en ese caso usar `RobustScaler`).*

---

## 4. Uso en Python (`scikit-learn`)

```python
from sklearn.preprocessing import StandardScaler

# 1. Instanciar el escalador
std_scaler = StandardScaler()

# 2. Calcular media/desviación SOLO en train y transformar
X_train_scaled = std_scaler.fit_transform(X_train)

# 3. Transformar test usando los parámetros aprendidos en train
X_test_scaled = std_scaler.transform(X_test)
```


## `with_mean=False` en `StandardScaler`

El hiperparámetro **`with_mean`** de `StandardScaler` (`sklearn.preprocessing`) controla si se resta o no la media ($\mu$) a los datos antes de dividir por la desviación estándar ($\sigma$). Por defecto es `True`.

---

### 1. ¿Por qué existe? (El problema con Matrices Dispersas)

* **Matriz dispersa (*Sparse Matrix*):** Es una matriz (como la salida de `OneHotEncoder` o *TF-IDF*) que contiene mayoritariamente ceros (`0`) y solo almacena las posiciones de los valores distintos de cero para ahorrar memoria RAM.
* **Qué pasa si `with_mean=True` (por defecto):**
  * La fórmula es $z = \frac{x - \mu}{\sigma}$.
  * Si la columna tiene media $\mu = 0.2$, todos los ceros pasan a valer $0 - 0.2 = -0.2$.
  * Al desaparecer los ceros, **se rompe la dispersidad** y la matriz se convierte en una matriz densa gigante, pudiendo agotar la memoria RAM (Scikit-Learn lanza un `ValueError` si intentas hacerlo directamente).

---

### 2. Cómo funciona `with_mean=False`

Al fijar `with_mean=False`, el escalador omite la resta de la media y aplica únicamente la división por la desviación estándar:

$$z = \frac{x}{\sigma}$$

* **Para los ceros:** $\frac{0}{\sigma} = 0$. Los ceros siguen siendo ceros, conservando intacta la estructura dispersa y el bajo consumo de RAM.
* **Para los demás valores:** Se escalan dividiéndolos por $\sigma$.

#### Compromiso matemático
* **Media resultante:** La columna **no** queda centrada en `0` (su nueva media es $\frac{\mu}{\sigma}$).
* **Desviación estándar resultante:** Sigue quedando exactamente en **`1`**, logrando que todas las columnas compartan la misma escala de dispersión.

---

## 3. Uso en Python (`scikit-learn`)

```python
from sklearn.preprocessing import StandardScaler

# Escalar una matriz dispersa sin romper su dispersidad ni llenar la RAM
sparse_scaler = StandardScaler(with_mean=False)
X_sparse_scaled = sparse_scaler.fit_transform(X_sparse)
```