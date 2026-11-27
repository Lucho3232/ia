Convierte una columna de **categorías** (palabras) en varias columnas de 0 y 1, para que el modelo pueda usarlas sin inventar un orden que no existe.

## El problema
Si codifico `rojo=0, verde=1, azul=2`, el modelo cree que `azul > rojo`. Los colores no tienen orden, así que eso es información falsa.

## La solución
Una columna nueva por cada categoría, con 1 si la fila tiene esa categoría y 0 si no.

| color | es_rojo | es_verde | es_azul |
|---|---|---|---|
| rojo | 1 | 0 | 0 |
| verde | 0 | 1 | 0 |
| azul | 0 | 0 | 1 |

Un solo `1` por fila ("one-hot"). Todas las categorías quedan igual de distintas entre sí.

## Uso
```python
from sklearn.preprocessing import OneHotEncoder

enc = OneHotEncoder(handle_unknown="ignore")
enc.fit(X_train[["color"]])                  # aprende las categorías
X_nuevo = enc.transform(X_test[["color"]])   # convierte a 0/1
```

- `fit`: aprende qué categorías existen (solo con train).
- `transform`: convierte usando esa lista.
- `handle_unknown="ignore"`: si aparece una categoría nueva en test, queda todo en 0 en vez de dar error.
- `sparse_output = False`: en vez de una matriz dispersa, retorna una matriz densa de Numpy
## Metodos útiles

```python
enc.categories_ # categorías aprendidas por feature 
enc.get_feature_names_out() # ['color_azul', 'color_rojo', ...] 
enc.transform(X_test[["color"]]) # matriz codificada 
enc.inverse_transform(encoded) # vuelve a las categorías originales
```
## Cuándo usarlo
- Sí: categorías sin orden y pocas (colores, ciudades, tipos).
- No: muchísimas categorías (IDs, códigos) -> demasiadas columnas.
- Si hay orden (`bajo < medio < alto`) -> [[OrdinalEncoder]].

## Detalle importante
Las columnas son redundantes (si no es rojo ni verde, es azul). Para regresión lineal básica se usa `drop="first"` y se borra una. Para árboles y otros modelos no hace falta.

