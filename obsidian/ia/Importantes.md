
## **Transformar los datos (Data Transformation)**

Significa modificar los datos originales para prepararlos para un modelo de Machine Learning.

Por ejemplo:

- Completar valores faltantes.

- Convertir texto en números.

- Escalar variables.

- Estandarizar variables.

- Eliminar características innecesarias.


Por lo tanto, **escalar y estandarizar son tipos de transformación**.

## **Escalar los datos (Feature Scaling)**

Significa modificar la magnitud de los valores numéricos para llevarlos a una escala determinada.

Por ejemplo, imaginá que tenés:

|Casa|Superficie|
|---|---|
|A|100|
|B|150|
|C|200|

Utilizando Min-Max Scaling, transformamos los valores para que estén entre 0 y 1.

$$
X_{scaled}=\frac{X-X_{min}}{X_{max}-X_{min}}
$$

Resultado:

|Original|Escalado|
|---|---|
|100|0|
|150|0.5|
|200|1|

Esto permite que las variables tengan magnitudes comparables.

### **Estandarizar los datos (Standardization)**

Es otra técnica de Feature Scaling.

En lugar de llevar los valores a un rango entre 0 y 1, los transforma utilizando la media y la desviación estándar.

La fórmula es:

$$
 z=\frac{x-\mu}{\sigma} 
$$

Donde:

- $x$: valor original.
    
- ${\mu}$: media de los datos.
    
- ${\sigma}$: desviación estándar.

La **desviación estándar** (también llamada **desviación típica**) es una ==medida estadística que calcula **qué tan dispersos o alejados están los datos** con respecto a su valor promedio o media==

$$
\sigma =\sqrt{\frac{\sum (X-\mu )^{2}}{N}}
$$

- **\($X$\)**: Cada valor del conjunto de datos.

- **\($\mu$)**: La media de la población.

- **\($N$)**: El número total de elementos en la población

---

## **Root Mean Squared Error (RMSE)**

Es la medida típica para medir en problemas de regresión

La fórmula es:

$$
RMSE = \sqrt{\frac{1}{m}\sum_{i=1}^{m}(y_i-\hat{y}_i)^2}
$$

Donde:

- \($m$\): cantidad de predicciones.

- \($y_i$\): valor real.

- \($\hat{y}_i$\): valor predicho.

### **1. Ejemplo sencillo**

Imaginá que entrenaste un modelo para predecir el precio de casas.

Obtenés estos resultados:

| Casa | Precio real | Predicción | Error   |
| ---- | ----------- | ---------- | ------- |
| A    | 100.000     | 110.000    | 10.000  |
| B    | 150.000     | 140.000    | -10.000 |
| C    | 200.000     | 180.000    | -20.000 |

El modelo tiene errores porque sus predicciones no coinciden exactamente con los precios reales.

El RMSE nos permite resumir esos errores en un único número.

**Paso 1. Calcular los errores**

`[10000,-10000,-20000]`

**Paso 2. Elevarlos al cuadrado**

`[100000000,100000000,400000000]`

**Paso 3. Calcular el promedio**

MSE = $\frac{100M+100M+400M}{3}$ 

MSE = 200.000.000 

**Paso 4. Calcular la raíz cuadrada**

RMSE = $\sqrt{200000000}$ 

Resultado

$\boxed{RMSE \approx 14.142}$ 

Esto significa que el error del modelo es de aproximadamente 14.142 unidades monetarias.

### **3. ¿Por qué se eleva al cuadrado?**

Hay dos razones importantes:

1. Evitar que los errores positivos y negativos se cancelen entre sí.
    
2. Penalizar más los errores grandes.
    

Por ejemplo:

- Error de 5 → al cuadrado: 25.
    
- Error de 10 → al cuadrado: 100.
    
- Error de 20 → al cuadrado: 400.
    

Cuanto mayor es el error, mucho más aumenta su contribución al resultado.

---
## Coeficiente de Correlación Estándar ($r$ de Pearson)

Métrica estadística que mide la **fuerza y la dirección de la relación lineal** entre dos variables numéricas continuas. En el análisis exploratorio de datos (EDA), sirve para identificar qué atributos (*features*) tienen mayor poder predictivo sobre la variable objetivo (*target*).

> [!info] Rango de valores: $[-1, +1]$
> El coeficiente $r$ siempre devuelve un número real entre **`-1`** y **`+1`**.

---

### Interpretación de valores

| Valor de $r$       | Tipo de relación                | Comportamiento gráfico                                                                         |
| :----------------- | :------------------------------ | :--------------------------------------------------------------------------------------------- |
| **Cercano a $+1$** | **Correlación positiva fuerte** | Cuando una variable sube, la otra también sube formando una diagonal ascendente estrecha.      |
| **Cercano a $0$**  | **Sin correlación lineal**      | Nube de puntos dispersa sin tendencia recta clara (las variables no muestran relación lineal). |
| **Cercano a $-1$** | **Correlación negativa fuerte** | Cuando una variable sube, la otra baja formando una diagonal descendente estrecha.             |

---

### Cálculo en Pandas (`df.corr()`)

```python
# Calcula la matriz de correlación entre todas las columnas numéricas
corr_matrix = housing.corr(numeric_only=True)

# Ordenar correlaciones respecto a la variable objetivo
corr_matrix["median_house_value"].sort_values(ascending=False)
```

### Limitaciones y trampas importantes

- **Solo detecta relaciones LINEALES:** Si dos variables tienen una relación curva fuerte (ej. una parábola en forma de U o un círculo), Pearson puede devolver **$r \approx 0$** aunque exista una dependencia total. Siempre complementar con gráficos de dispersión.
-  **Ignora la pendiente de la recta:** Una línea muy empinada y una casi plana tienen exactamente el mismo $r = 1.0$ si los puntos caen sobre la recta; solo importa qué tan pegados están los puntos a la línea.
- **Correlación $\neq$ Causalidad:** Que dos variables se muevan juntas no significa que una sea la causa de la otra (puede existir una tercera variable oculta).


