"""
--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 4] Reparto de Bonos por Desempenio en Fila
--------------------------------------------------------------------------------
En una oficina hay n empleados sentados en fila en un orden fijo. Se recibe un
arreglo de n enteros positivos donde calificaciones[i] representa la evaluacion
de desempenio del empleado en la posicion i.

La empresa debe repartir bonos (en cantidad entera positiva) a cada empleado
respetando dos reglas:
1. Todo empleado debe recibir al menos 1 bono.
2. Si un empleado tiene una calificacion estrictamente mayor que la de alguno de
   sus vecinos inmediatos (el de su izquierda i-1 o el de su derecha i+1, si
   existen), entonces debe recibir estrictamente mas bonos que ese vecino.
   (Si dos vecinos tienen la misma calificacion, no hay restriccion entre ellos).

Implementar un algoritmo greedy que determine cuantos bonos asignar a cada
empleado de forma de minimizar la cantidad total de bonos repartidos, en tiempo
O(n).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

Ejemplo: Para calificaciones = [1, 3, 4, 3, 2, 1], la asignacion optima es
[1, 2, 4, 3, 2, 1], con un total de 13 bonos.
Para calificaciones = [1, 2, 2, 1], la asignacion optima es [1, 2, 2, 1] (total 6).

"""

"""
planteo:


"""