importar pandas:
```
import pandas as pd
```

## Crear una serie

Crear un Serie:
```
s = pd.Series([2,-1,3,5])
```

--- 

Poner index determinado:
```
s2 = pd.Series([68, 83, 112, 68], index=["alice", "bob", "charles", "darwin"])
```

Podes usar la Serie como un diccionario:
```
s2["bob"] --> 83
```

Para hacerlo mas claro, tenemos que especificar si estamos accediendo por la etiqueta o por el indice:
<%
s2.loc["bob]
s2.iloc[1]
%>

Tambien se puede hacer slice. Extrae desde el principio hasta el final sin incluir:
<%
s2.iloc[1:3] -> desde la posicion 1 hasta la 3 sin incluir
%>

Podemos crear una Serie a partir de un objeto. **Las claves son el indice**
<%
weights = {"alice": 68, "bob": 83, "colin": 86, "darwin": 68}

s3 = pd.Series(weights)
%>

---
Tambien podemos definir de manera explicita lo que queremos en la Serie:
<%
s4 = pd.Series(weights, index=["colin", "alice"])
%>

==🔴**output**==:
colin    86
alice    68

---

## Alineamiento automático

Pandas, cuando realiza operaciones entre dos o más `Series`, compara sus índices para hacer coincidir los elementos, en lugar de hacerlo simplemente por su posición.

---

## Inicializar Serie con un escalar como valores

Podemos inicializar una Serie con un escalar como valores y una lista de indices

<%
meaning = pd.Series(42, ["life", "universe", "everything"])
%>

---

## Una Serie puede tener un nombre

<%
s6 = pd.Series([83, 68], index=["bob", "alice"], name="weights")
%>

---

## Plotear una Serie

En matplotlib se puede plotear una Serie:

<%
temperatures = [4.4,5.1,6.1,6.2,6.1,6.1,5.7,5.2,4.7,4.1,3.9,3.5]

s7 = pd.Series(temperatures, name="Temperature")

s7.plot()

plt.show()
```

%>

