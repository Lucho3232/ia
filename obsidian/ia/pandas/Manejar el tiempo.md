### Representar períodos y frecuencias

Puede representar períodos de tiempo, como:

- `2016Q3`: tercer trimestre de 2016.
    
- `monthly`: frecuencia mensual.
    
- `daily`: frecuencia diaria.
    
- `hourly`: frecuencia horaria.


---
### Convertir períodos en fechas reales y viceversa

Por ejemplo, convertir el tercer trimestre de 2016 en fechas concretas, o agrupar fechas dentro de un trimestre.

### Remuestrear datos (Resampling)

Permite cambiar la frecuencia de los datos.

Por ejemplo, si tenés precios registrados cada hora, podés agruparlos para obtener un precio promedio diario.

### Manejar zonas horarias (Timezones)

Permite trabajar con fechas y horas de diferentes zonas horarias, como Argentina, Nueva York o Londres.

### pd.date_range()

Es una función de Pandas que permite generar automáticamente una secuencia de fechas y horas.

```
fechas = pd.date_range(
    start="2016-10-29 17:30",
    periods=12,
    freq="h"
)
```

|Parámetro|Significado|
|---|---|
|`start`|Fecha y hora de inicio.|
|`periods`|Cantidad de fechas que queremos generar.|
|`freq`|Frecuencia o intervalo entre fechas.|

## Resamples

**Resampling (remuestreo)** es una técnica que permite cambiar la frecuencia temporal de un conjunto de datos.

### .resample()

Es un método de Pandas que permite agrupar datos según intervalos de tiempo.

Por ejemplo:

<%
fechas = pd.date_range(
    start="2026-11-10",
    periods=6,
    freq="h"
)

precios = pd.Series(
    [100, 110, 120, 130, 140, 150],
    index=fechas
)
%>

|Hora|Precio|
|---|---|
|00:00|100|
|01:00|110|
|02:00|120|
|03:00|130|
|04:00|140|
|05:00|150|
Ahora queremos agrupar los precios cada 3 horas:

<%
resultado = precios.resample("3h").mean()

print(resultado)
%>

Resultado:

| Intervalo     | Promedio |
| ------------- | -------- |
| 00:00 - 02:00 | 110      |
| 03:00 - 05:00 | 140      |

¿Qué ocurrió?

1. `.resample("3h")` agrupó los datos en intervalos de tres horas.
    
2. `.mean()` calculó el promedio de cada grupo.
    

Importante: `resample()` necesita que los datos tengan un índice temporal, como `DatetimeIndex`.

---
### .mean()

Calcula la media o promedio de los valores de cada intervalo.

<%
precios.resample("3h").mean()
%>

Ejemplo:

$(100+110+120)/3 = 120$

Se utiliza cuando queremos conocer el valor promedio de un período.

---
### .min() y .max()

Obtiene el valor mínimo de cada intervalo y max el máximo.

<%
precios.resample("3h").min()
%>

Resultado:

| Intervalo     | Mínimo |
| ------------- | ------ |
| 00:00 - 02:00 | 100    |
| 03:00 - 05:00 | 130    |

---
### .apply()

Permite aplicar una función personalizada a cada grupo de datos.

Es decir, en lugar de utilizar una operación predeterminada como `.mean()` o `.min()`, podés definir qué cálculo querés realizar.

Por ejemplo, queremos calcular la diferencia entre el precio máximo y el mínimo de cada intervalo:

<%
resultado = precios.resample("3h").apply(
    lambda grupo: grupo.max() - grupo.min()
)
%>

Resultado:

|Intervalo|Diferencia|
|---|---|
|00:00 - 02:00|20|
|03:00 - 05:00|20|

---

### .interpolate()

Permite completar valores faltantes (`NaN`) estimando cuáles podrían ser sus valores.

Por ejemplo, tenemos esta serie:

<%
datos = pd.Series(
    [10, None, 30, None, 50]
)

resultado = datos.interpolate()

print(resultado)
%>

Resultado:

```
0    10.0
1    20.0
2    30.0
3    40.0
4    50.0
```

---

### .head()

.head() muestra los n primeros registros de una Series:

<%
temp_series_freq_15min.head(10)
%>
o
<%
temp_series_freq_15min.head(n=10)
%>

---

### .Timestamp(fecha especifica) -> crear una fecha

<%
fecha = pd.Timestamp("2026-11-15 10:30")
%>

Podemos acceder a la información de una fecha:

| Atributo     | Resultado  | Significado                  |
| ------------ | ---------- | ---------------------------- |
| `.year`      | 2026       | Año                          |
| `.month`     | 11         | Mes                          |
| `.day`       | 15         | Día                          |
| `.hour`      | 14         | Hora                         |
| `.minute`    | 35         | Minutos                      |
| `.second`    | 20         | Segundos                     |
| `.dayofweek` | 6          | Día de la semana (lunes = 0) |
| `.dayofyear` | 319        | Día del año                  |
| `.date`      | 2026-11-15 | Solo fecha                   |

---

### .Timedelta() -> permite sumar o restar tiempo
<%
nueva_fecha = fecha - pd.Timedelta(hours=2) -> le resta 2 horas a fecha
%>