**NumPy** (Numerical Python) es una biblioteca de código abierto para el lenguaje de programación Python, diseñada para realizar **cálculos numéricos y científicos** de forma rápida y eficiente

**import numpy as np**: importa numpy

**np.zeros(5)** -> crea un array de 5 ceros

**np.zeros((3,4))** -> crea una matriz de 3 filas y 4 columnas

* Cada dimensión en numpy es llamado **axis**
* El numero de axis se llama **rank**
* El **shape** es una tupla de números enteros que indica la cantidad de elementos que contiene el arreglo en cada una de sus dimensiones o ejes. Ej: Array 2D -> (3,4)
* El **size** del array es el numero de elementos del array o matriz. En este caso, 3x4=12

**a.ndim** -> donde a es la matriz o el array. Este comando es igual a *len(a.shape)*

**np.ones(5)** -> crea un array de 5 elementos con todos 1

**np.full((3,4), np.pi)** -> crea una matriz 3x4 llena de numeros pi

**np.empty((2,3))** -> crea una matriz vacía. La tenes que llenar despues.

**np.array(`[[1,2,3],[4,5,6]]`)** -> crea un array pero al estilo python nativo

**np.arange(1,5)** -> crea un array de 4 elementos, del 1 al 4 inclusive. Si queres poner un parametro de separacion tenes que agregar a lo ultimo: **np.arange(1,5,0.5)**

**np.linspace(inicio,final,cantidad)** -> cantidad de numeros que se generan de misma distancia entre el inicio y final. **Ej: inicio=0, final=10, cantidad=5 -> `[0. 2.5 5. 7.5 10.]`**


