---

---
## 1. Idea central en una línea

> **e** es la base del crecimiento continuo. **ln** es su operación inversa: dice _cuánto crecimiento continuo hizo falta_ para llegar a un valor.

```
e^x   →  "crezco continuamente x veces"   →  da un valor
ln(y) →  "¿cuánto crecimiento hizo falta para llegar a y?"  →  da x
```

---

## 2. Crecimiento multiplicativo (base para todo)

Crecer multiplicativamente = **repetir "valor actual × factor"**.

```
valor_final = valor_inicial · factor^t
```

- **factor** = `1 + crecimiento`. El **1** representa "lo que ya tenías", el resto es lo que ganás.
- **t** = cantidad de veces que se aplica (el exponente es abreviatura de "multiplicar t veces").

|Crecimiento|Factor|
|---|---|
|+5%|1.05|
|+100%|2|
|−20%|0.8|

> [!tip] Factor > 1 explota, factor < 1 decae Bacterias (factor 2), video viral (1.5), radiactividad (0.5), café que se enfría (0.9)... todo es la misma fórmula.

### Ejemplos fuera de la economía

|Fenómeno|Factor por paso|Resultado|
|---|---|---|
|Bacterias que se duplican por hora|2|24 h → 16.777.216|
|Doblar papel (0.1 mm)|2 por doblez|42 dobleces → ~440.000 km|
|Video viral|1.5 por hora|20 h: 100 → ~332.000 personas|
|Decaimiento radiactivo|0.5 por vida media|10 vidas medias → ~0.1%|
|Café enfriándose|0.9 por minuto|diferencia de 60 °C → 7.3 °C a los 20 min|
|Learning rate decay|0.9 por época|`0.1 · 0.9^10 ≈ 0.035`|

---

## 3. De dónde sale e

### Interés compuesto (Bernoulli, 1683)

Depositás $1 con 100% de interés anual, pagado **n veces por año**:

- En cada pago ganás `1/n`.
- Cada período multiplica por `(1 + 1/n)`.
- Se repite `n` veces.

```
valor = (1 + 1/n)^n
```

|n (pagos por año)|Resultado|
|---|---|
|1|2.0000|
|2|2.2500|
|12|2.6130|
|365|2.7146|
|1.000.000|2.7182805|
|∞|**2.718281828...** = e|

Más pagos = más ganancia, pero **no crece sin límite**: converge a un valor fijo.

$$e = \lim_{n \to \infty} \left(1 + \frac{1}{n}\right)^n$$

### Qué significan el "1" y las dos "n"

- **El 1**: lo que ya tenías (el 100%). Si no estuviera, perderías el capital en cada paso.
- **La n de abajo (`1/n`)**: reparte el 100% de crecimiento en n partes.
- **La n del exponente**: cuántas veces se aplica la multiplicación.

### Por qué "de Euler"

Bernoulli descubrió el límite, pero **Leonhard Euler** (siglo XVIII) lo estudió a fondo, lo llamó **e** y mostró cuánto aparece en matemática.

### Valor

```
e ≈ 2.718281828459045
```

Es **irracional** (decimales infinitos sin patrón) y **trascendente** (no es raíz de ningún polinomio con coeficientes enteros), igual que π.

---

## 4. Otras formas de definir e

### Serie infinita

$$e = \sum_{k=0}^{\infty} \frac{1}{k!} = 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \dots$$

Converge muy rápido: con solo 10 términos ya tenés 7 decimales correctos.

### Función exponencial

$$e^x = \sum_{k=0}^{\infty} \frac{x^k}{k!}$$

### Por derivadas (la definición más "natural")

`e^x` es **la única función que es igual a su propia derivada**:

```
d/dx e^x = e^x
```

Su velocidad de crecimiento en cada punto es igual a su valor en ese punto. Por eso modela todo lo que **crece proporcional a lo que ya hay**.

---

## 5. Crecimiento continuo: e^t

Con 100% anual y capitalización continua:

```
Año 0: 1
Año 1: e      ≈ 2.718
Año 2: e²     ≈ 7.389
Año 3: e³     ≈ 20.09
```

Cada año se multiplica **por el mismo factor e**, así que después de t años: **e^t**.

### Fórmula general (tasa r, tiempo t)

$$V = V_0 \cdot e^{r \cdot t}$$

### Sobre los años siguientes

La fórmula **no cambia** al pasar el primer año: lo que cambia es el valor inicial.

```
valor_final = valor_inicial · factor_de_un_año
```

- Con n finito: `(1 + 1/n)^n · (1 + 1/n)^n = (1 + 1/n)^(2n)`
- Con n → ∞: `e · e = e²`

> [!warning] Error típico `(e + 1/n)^n` **no** es la fórmula del segundo año. e ya incluye todo el crecimiento del primer año; después se **multiplica**, no se le suma `1/n`.

### Verificación numérica (2 años, n = 365)

|Cálculo|Resultado|
|---|---|
|`(1 + 1/365)^730`|7.3858|
|`e · (1 + 1/365)^365`|7.3790|
|`e²`|7.3891|

---

## 6. Qué es el logaritmo

### Definición

El logaritmo es la **operación inversa de la potencia**.

```
log_b(x) = y   ⟺   b^y = x
```

"¿A qué exponente hay que elevar la base b para obtener x?"

```
log10(1000) = 3     porque 10^3 = 1000
log2(8)     = 3     porque 2^3  = 8
ln(e^2)     = 2     porque e^2  = e^2
```

### Tabla de log10

|x|log10(x)|
|---|---|
|10|1|
|100|2|
|1.000|3|
|10.000|4|
|1.000.000|6|

Cada vez que multiplicás por 10, el log **suma 1**. Un rango enorme se comprime a uno chico.

### Propiedades clave

```
log(a · b) = log(a) + log(b)      multiplicación → suma
log(a / b) = log(a) − log(b)      división → resta
log(a^n)   = n · log(a)           potencia → multiplicación
log(1)     = 0
log(0)     → −∞  (no definido)
log(x<0)   → no definido en los reales
```

### Para qué se inventó

**John Napier, 1614.** Los astrónomos y navegantes tenían que multiplicar números enormes a mano. Con tablas de logaritmos:

1. Buscar `log(a)` y `log(b)`.
2. **Sumarlos** (fácil).
3. Buscar qué número tiene ese logaritmo.

Se usó ~350 años (reglas de cálculo / _slide rules_) hasta las calculadoras.

> [!info] Orden histórico El logaritmo se inventó **antes** que e y para otro fin. Después se descubrió que el log "natural" y e están profundamente conectados.

---

## 7. ln: el logaritmo natural

`ln(x)` = logaritmo en **base e**.

$$\ln(x) = \log_e(x)$$

### Es la inversa de e^x

```
ln(e^x) = x
e^(ln x) = x
```

### Valores útiles

|Expresión|Valor|
|---|---|
|`ln(1)`|0|
|`ln(e)`|1|
|`ln(2)`|0.693|
|`ln(10)`|2.303|
|`ln(100)`|4.605|
|`ln(0.5)`|−0.693|

### Definición geométrica

`ln(x)` es el **área bajo la curva 1/t entre t = 1 y t = x**:

$$\ln(x) = \int_1^x \frac{1}{t},dt$$

Esa es una de las razones por las que se llama **natural**: aparece sola, sin elegir una base.

### Derivada

```
d/dx ln(x) = 1/x
d/dx e^x   = e^x
```

Con otras bases aparecen constantes extra; con e las fórmulas quedan limpias.

### Qué mide ln

- `e^x`: "si crezco continuamente al 100% durante x períodos, ¿cuánto tengo?"
- `ln(y)`: "si quiero llegar a y, ¿**cuántos períodos** de crecimiento continuo necesito?"

Ejemplo: ¿cuánto tiempo hasta 7.39? → `ln(7.39) = 2` años.

---

## 8. Relación entre e y ln (resumen)

||`e^x`|`ln(x)`|
|---|---|---|
|Pregunta|¿Cuánto tengo tras x pasos continuos?|¿Cuántos pasos necesito para llegar a x?|
|Entrada|tiempo / exponente|valor final|
|Salida|valor final|tiempo / exponente|
|Gráfico|explota hacia arriba|crece cada vez más lento|
|Dominio|todos los reales|solo x > 0|

```
e^(ln x) = x          ln(e^x) = x
```

Los gráficos son **espejos** uno del otro respecto a la recta `y = x`.

---

## 9. Cambio de base

$$\log_b(x) = \frac{\ln(x)}{\ln(b)}$$

```
ln(x) = 2.3026 · log10(x)
log2(x) = ln(x) / ln(2) = ln(x) / 0.693
```

Cambiar de base **solo multiplica por una constante**. Para achicar colas pesadas, ln, log10 y log2 dan **la misma forma de distribución**; solo cambia la escala del eje.

---

## 10. Más usos de e y ln

### Tiempo de duplicación

¿Cuánto tarda en duplicarse algo que crece al `r` por período?

$$t = \frac{\ln 2}{\ln(1 + r)} \approx \frac{0.693}{r}$$

**Regla del 72:** `t ≈ 72 / (r en %)`. A 6% por período, se duplica en ~12.

### Vida media

Decaimiento `N(t) = N0 · e^(-λt)`. Vida media: `t½ = ln(2)/λ`.

### Aproximación para valores chicos

```
ln(1 + x) ≈ x     cuando x es chico
e^x ≈ 1 + x       cuando x es chico
```

Ejemplo: `ln(1.05) = 0.0488 ≈ 0.05`. Por eso, **una diferencia de logs ≈ cambio porcentual**.

### Retornos logarítmicos

Los logs convierten multiplicaciones en sumas, así que los cambios porcentuales sucesivos **se suman** en escala log.

### Distribución normal

La campana usa e:

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}, e^{-\frac{(x-\mu)^2}{2\sigma^2}}$$

### Identidad de Euler

$$e^{i\pi} + 1 = 0$$

Conecta e, π, i, 1 y 0 en una sola ecuación.

---

## 11. Dónde aparecen en Machine Learning

|Dónde|Cómo se usa|
|---|---|
|**Transformación log** de features con cola pesada|`np.log(x)` comprime escalas multiplicativas|
|**RBF gaussiana**|`exp(-γ (x - c)²)`, ver [[RBF]]|
|**Sigmoide** (regresión logística)|`1 / (1 + e^(-z))`|
|**Softmax**|`e^(z_i) / Σ e^(z_j)`|
|**Log-loss / entropía cruzada**|`-Σ y · ln(p)`|
|**Log-likelihood**|sumar logs en vez de multiplicar probabilidades|
|**Entropía** (Isolation Forest, árboles)|`-Σ p · ln(p)`|
|**Learning rate decay exponencial**|`lr · e^(-kt)`|

### Por qué se usa log en vez de multiplicar probabilidades

Multiplicar muchas probabilidades chicas da números minúsculos (underflow). Con logs, el producto se vuelve **suma** y es numéricamente estable.

### Transformar features con cola pesada

```python
import numpy as np

housing["population_log"] = np.log(housing["population"])
```

> [!warning] Solo valores positivos `np.log(0)` = `-inf` y `np.log(negativo)` = `nan`. Si hay ceros, usar `np.log1p(x)` = `ln(1 + x)`.

### Funciones inversas en Scikit-Learn

Si transformás el **target** con log, tenés que deshacerlo para interpretar las predicciones:

```python
from sklearn.compose import TransformedTargetRegressor
from sklearn.linear_model import LinearRegression

model = TransformedTargetRegressor(
    LinearRegression(),
    func=np.log,
    inverse_func=np.exp,
)
```

(`np.log` y `np.exp` son inversas: justamente `e^(ln x) = x`.)

### Ejemplo: por qué log ayuda con `population`

`population` sigue una ley de potencias (distritos de 10.000 hab. solo 10x menos frecuentes que los de 1.000). En escala log, pasa a ser casi una campana. En `median_income` el efecto es mucho más chico porque su cola es suave.

---

## 12. En código (NumPy)

```python
import numpy as np

np.e                    # 2.718281828...
np.exp(1)               # e
np.exp(2)               # e² = 7.389...
np.log(np.e)            # 1.0
np.log(100)             # 4.605...  (ln, natural)
np.log10(100)           # 2.0       (base 10)
np.log2(8)              # 3.0       (base 2)
np.exp(np.log(100))     # 100.0     (se anulan)
np.log1p(0)             # 0.0       (ln(1+0))
np.expm1(0)             # 0.0       (e^0 - 1)
```

> [!warning] En Python/NumPy `log` es el **natural** `np.log` = ln. Para base 10 usar `np.log10`.

---

## 13. Errores típicos

- Pensar que `(e + 1/n)^n` es la fórmula del segundo año. **No**: se multiplica por el factor de un año.
- Creer que `log` en NumPy es base 10. Es **natural**.
- Aplicar log a datos con ceros o negativos.
- Esperar que el log cambie mucho una feature que ya es casi simétrica (ej: `median_income`).
- Confundir `pd.cut` (límites fijos, conserva la forma) con `pd.qcut` (cuantiles, distribución casi uniforme).

---

## 14. Ejercicios

1. ¿Cuánto vale `ln(e^5)`? → **5**
2. ¿Cuánto es `e^(ln 20)`? → **20**
3. Algo crece 7% por año. ¿Cuántos años tarda en duplicarse? → `ln 2 / ln 1.07 ≈ 10.2` (regla del 72: ~10.3)
4. Una población de 100 crece con factor 1.5 por hora. ¿Cuántas horas hasta 1.000.000? → `ln(10.000)/ln(1.5) ≈ 22.7`
5. Calculá `ln(1000)` sabiendo que `ln(10) = 2.303`. → `3 · 2.303 = 6.908`

---

## 15. Resumen para repasar

- **Crecimiento multiplicativo**: valor × factor, repetido t veces → exponente.
- **e**: límite de `(1 + 1/n)^n`. Base del crecimiento continuo. `e ≈ 2.718`.
- **e^x**: única función igual a su derivada.
- **Logaritmo**: inversa de la potencia. Convierte multiplicaciones en sumas.
- **ln**: logaritmo en base e. Inversa de `e^x`. Mide "cuánto crecimiento continuo hace falta".
- **Cambiar de base** solo multiplica por una constante.
- **En ML**: log para achicar colas pesadas, exp/ln en sigmoide, softmax, RBF y log-loss.
- **Cuidado**: `log` de cero o negativos no existe → `log1p`.