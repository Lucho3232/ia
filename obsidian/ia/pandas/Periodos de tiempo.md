
## .period_range()

podemos usar periodos de tiempo, en lugar de fechas.

<%
quarters = pd.period_range('2016Q1', periods=8, freq='Q') -> los trimestres de 2016 y 2017, porque son 8 periodos
%>

Podemos añadir un numero N (un escalar), por ejemplo 3, va a empezar del cuarto trimestre:

<%
print(quarters+3)
%>

---

## .asfreq(): as frequency -> "con la frecuencia de"

Cambia la frecuencia del `PeriodIndex`. 

<%
quarters.asfreq("M")
%>

Output:
```
PeriodIndex(['2016-03', '2016-06', '2016-09', '2016-12', '2017-03', '2017-06',
             '2017-09', '2017-12'],
```

Por defecto asfreq devuelve el final de ese periodo, en este caso como los trimestres son 3 meses, devuelve el 3er mes. Podemos cambiarlo:

<%
quarters.asfreq("M", how="start")
%>

---

## .to_timestamp() -> convertir periodos en timestamps

<%
quarters.to_timestamp(how="end", freq="h")
%>

Output:
```
DatetimeIndex(['2016-03-31 23:59:59.999999', '2016-06-30 23:59:59.999999',
               '2016-09-30 23:59:59.999999', '2016-12-31 23:59:59.999999',
               '2017-03-31 23:59:59.999999', '2017-06-30 23:59:59.999999',
               '2017-09-30 23:59:59.999999', '2017-12-31 23:59:59.999999'],
              dtype='datetime64[us]', freq=None)
```

---

## .to_period() -> convierte de timestamp a period

<%
quarters.to_period()
%>

Output:
```
PeriodIndex(['2016Q1', '2016Q2', '2016Q3', '2016Q4', '2017Q1', '2017Q2',
             '2017Q3', '2017Q4'],
            dtype='period[Q-DEC]')
```

