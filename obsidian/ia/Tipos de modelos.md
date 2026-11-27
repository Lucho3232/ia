
## Regresión lineal (Linear Regression)

Es un modelo que busca encontrar una relación matemática entre las variables de entrada (X) y el resultado que queremos predecir (y).

Ejemplo: predecir la satisfacción con la vida de un país según su PBI per cápita.

La idea es encontrar una recta que se ajuste lo mejor posible a los datos.

$Y = a + xb$

- `X`: variable predictora (PBI per cápita).
    
- `y`: valor real que queremos predecir (satisfacción).
    
- `a`: intercepto, punto donde la recta corta el eje Y.
    
- `b`: pendiente de la recta.
    
- `y`: predicción del modelo.
![[Pasted image 20261116002439.png]]


---


## K-Nearest Neighbors (KNN)

Es un algoritmo que realiza predicciones buscando los ejemplos más similares al que queremos predecir.

En lugar de encontrar una recta, busca los K vecinos más cercanos.

Ejemplo: queremos predecir la satisfacción de Puerto Rico.

Los tres países más cercanos según su PBI per cápita son:

|País|Satisfacción|
|---|---|
|Polonia|6.1|
|Estonia|5.7|
|Portugal|5.4|

Con `K = 3`:
$$
\hat{y}=\frac{6.1+5.7+5.4}{3}=5.73 
$$

