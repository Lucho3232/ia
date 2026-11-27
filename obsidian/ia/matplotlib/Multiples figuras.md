
Cada figura tiene que contener mas de un subplot. Por defecto matplotlib crea figure(1).

Ejemplo para crear multiples figuras y adentro subplots: 

```
plt.figure(1)

plt.subplot(211)

plt.plot(x, x**2)

plt.subplot(212)

plt.plot(x, x**3)

  

plt.figure(2, figsize=(10, 5)) // Te crea una figura 10 de alto y 5 de largo

plt.subplot(121)

plt.plot(x, x**4)

plt.subplot(122)

plt.plot(x, x**5)
  

plt.figure(1)      # back to figure 1, current subplot is 212 (bottom)

plt.plot(x, -x**3, "r:")

  

plt.show()
```


![[Pasted image 20261108195031.png]]