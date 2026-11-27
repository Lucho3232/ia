## Contexto
Antes de escalar (min-max o standardization) hay que revisar la **forma de la distribución** de cada feature. Algunas distribuciones hacen que el escalado funcione mal.


---

## 1. Colas pesadas (heavy tails)

### Problema
- Hay valores extremos lejos de la media que **no son exponencialmente raros**.
- Min-max y standardization **aplastan** casi todos los valores en un rango diminuto.
- El modelo pierde información útil.

### Ejemplo del libro
`population`: sigue una **ley de potencias** (power law).
- Distritos de 10.000 hab. son solo 10x menos frecuentes que los de 1.000 hab.

### Soluciones
**Transformar ANTES de escalar.**

| Caso | Transformación |
|---|---|
| Cola a la derecha, positivos | Raíz cuadrada o potencia entre 0 y 1 |
| Cola muy larga (power law) | **Logaritmo** |
| Alternativa | **Bucketizing** (percentiles) |

```python
import numpy as np
housing["population_log"] = np.log(housing["population"])
```

> [!warning] Solo valores positivos
> `log(0)` = -inf. Si hay ceros usar `np.log1p(x)` = log(1 + x).

### Bucketizing
- Cortar en cubetas de igual tamaño (misma cantidad de datos en cada una).
- Reemplazar cada valor por el índice de su cubeta o su percentil.
- Resultado: distribución casi **uniforme**, no hace falta más escalado (o se divide por la cantidad de cubetas para llevarlo a 0-1).

---

## 2. Distribuciones multimodales

### Problema
Dos o más picos (modas), ej: `housing_median_age`. Un modelo lineal con un solo número no puede aprender reglas distintas por rango.

### Solución A: Bucketizar + OneHotEncoder
- Cortar en cubetas y tratar el **índice como categoría** (no como número).
- Codificar con [[OneHotEncoder]].
- No usar demasiadas cubetas (cada una = una columna nueva).
- Permite aprender reglas distintas por rango.

### Solución B: Similitud con RBF
Agregar **una feature por cada moda** que mida qué tan cerca está el valor de esa moda.

---

## 3. RBF (Radial Basis Function)

**Definición:** función que depende **solo de la distancia** entre el valor de entrada y un punto fijo.

**RBF gaussiana:**
```
similitud = exp(-γ · (x - c)²)
```
- `x`: valor de la feature
- `c`: punto de referencia (la moda)
- `γ` (gamma): hiperparámetro

### Comportamiento
- `x = c` → similitud = **1** (máxima)
- `x` lejos de `c` → similitud → **0**

### Efecto de gamma
- **γ grande** → campana angosta (solo valores muy cercanos)
- **γ chica** → campana ancha (decae lento)

### Código
```python
from sklearn.metrics.pairwise import rbf_kernel
age_simil_35 = rbf_kernel(housing[["housing_median_age"]], [[35]], gamma=0.1)
```
- Doble corchete `[[...]]` → la función espera datos 2D.
- Devuelve valores entre 0 y 1.

### RBF vs. cubetas
- Cubetas: cambio **brusco** entre categorías.
- RBF: cambio **suave** y continuo.

---

## 4. Logaritmo (repaso)

- Es la operación **inversa de la potencia**: `log₁₀(1000) = 3` porque `10³ = 1000`.
- Convierte **multiplicaciones en sumas**: cada x10 suma +1.
- Comprime rangos enormes → reduce el peso de los extremos.
- `np.log` = logaritmo natural (base *e*).

---

## Resumen

| Problema | Soluciones |
|---|---|
| Cola pesada | Raíz / potencia 0-1, **log**, bucketizing por percentiles |
| Multimodal | Bucketizing + OneHotEncoder, **features RBF** |

> [!tip] Idea central
> Transformar la feature para que el modelo vea mejor la información que la distribución original le esconde.