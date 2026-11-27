Pandas distingue entre una fecha que tiene zona horaria y una que no la tiene.

## tz_localize(): asignar una zona horaria

ejemplo:
<%
dates = pd.date_range(
    start="2026-11-14 10:00",
    periods=3,
    freq="h"
)

dates_argentina = dates.tz_localize(
    "America/Argentina/Buenos_Aires"
)

print(dates_argentina)
%>

Output:
```
2026-11-14 10:00:00-03:00
2026-11-14 11:00:00-03:00
2026-11-14 12:00:00-03:00
```

==🔴Importante==: -03:00 no significa que le resta la hora, significa UTC-3, por lo tanto siguen siendo las 10:00

---

## tz_convert(): convertir a otra zona horaria

`tz_convert()` necesita que la fecha ya tenga una zona horaria. Si intentás convertir una fecha sin zona horaria, Pandas dará un error.

<%
dates_london = dates_argentina.tz_convert(
    "Europe/London"
)
%>

Output:
```
2026-11-14 13:00:00+00:00
2026-11-14 14:00:00+00:00
2026-11-14 15:00:00+00:00
```

---

## ambiguous: tiempo ambiguo

El problema aparece en los países que utilizan el horario de verano (Daylight Saving Time o DST).

En algunos lugares, dos veces al año se modifica el reloj:

- En primavera, el reloj se adelanta una hora.
    
- En otoño, el reloj se atrasa una hora.

<%
fechas = pd.date_range("2026-11-01 01:00", periods=4, freq="30min")
%>

`Supongamos que tenemos la secuencia exacta sin zona horaria:`
<%
serie_naive = pd.to_datetime([ 
	"2026-11-01 01:00:00", 
	"2026-11-01 01:30:00", # Primera vez (EDT -04:00)
	"2026-11-01 01:30:00", # Segunda vez (EST -05:00)
	"2026-11-01 02:00:00" 
])



serie_localizada = serie_naive.tz_localize("America/New_York", ambiguous="infer")

print(serie_localizada)
%>

Resultado:
```
DatetimeIndex([
'2026-11-01 01:00:00-04:00',
'2026-11-01 01:30:00-04:00',
'2026-11-01 01:30:00-05:00',
'2026-11-01 02:00:00-05:00'],
dtype='datetime64[ns, America/New_York]', freq=None)
```

