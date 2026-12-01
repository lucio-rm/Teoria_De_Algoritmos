"""
--------------------------------------------------------------------------------
[GREEDY T2 - EJERCICIO 8] Fusion de Archivos de Logs en el Servidor
--------------------------------------------------------------------------------
Un sistema de monitoreo genero n archivos de logs independientes, cuyos tamanios
en MB vienen dados en una lista T = [t_1, t_2, ..., t_n]. Se necesita fusionar
todos los archivos en un unico archivo consolidado.

La herramienta de fusion solo puede combinar dos archivos por vez: fusionar un
archivo de tamanio X con uno de tamanio Y genera un nuevo archivo de tamanio
X + Y, y el proceso demora exactamente X + Y segundos. Este nuevo archivo
vuelve a quedar disponible para futuras fusiones.

Implementar un algoritmo greedy que determine el orden de fusiones para
consolidar los n archivos en el menor tiempo total acumulado posible.

Este problema puede resolverse de forma optima, y se espera que asi se resuelva.
Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy (prestar atencion a si el estado de los elementos cambia en
cada iteracion). Justificar que la solucion es siempre optima.

Ejemplo: Para T = [4, 3, 2, 6]:
- Fusionar 2 y 3 (costo 5) -> quedan [4, 5, 6].
- Fusionar 4 y 5 (costo 9) -> quedan [9, 6].
- Fusionar 9 y 6 (costo 15) -> queda [15].
Costo total minimo: 5 + 9 + 15 = 29.

"""

"""
planteo:


"""