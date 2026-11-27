Transformador de `sklearn.preprocessing` que convierte variables categóricas (texto) en **números enteros consecutivos** (`0, 1, 2, ...`).

importar:
```python
from sklear.preprocessing import OrdinalEncoder
```

> [!warning] Cuándo usarlo (y cuándo NO)
> - **Ideal para variables ordinales:** Categorías que tienen un orden o jerarquía natural (ej. `'bajo' < 'medio' < 'alto'`, o `'malo'`, `'regular'`, `'bueno'`).
> - **Evitar en variables nominales (sin orden):** Como `ocean_proximity` (`'<1H OCEAN'`, `'INLAND'`, `'NEAR OCEAN'`), porque los modelos asumen que dos números cercanos son más parecidos entre sí (`0` y `1`) que dos números lejanos (`0` y `4`), inventando una relación falsa. Para esos casos usar OneHotEncoder en Scikit-Learn.

---

## Sintaxis y ejemplo de uso

```python
from sklearn.preprocessing import OrdinalEncoder

# Importante: usar doble corchete [[...]] para pasar un DataFrame 2D
housing_cat = housing[["ocean_proximity"]]

ordinal_encoder = OrdinalEncoder()
housing_cat_encoded = ordinal_encoder.fit_transform(housing_cat)

# Consultar el mapeo aprendido (ordenado alfabéticamente por defecto)
print(ordinal_encoder.categories_)
```