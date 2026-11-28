"""

--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 1] Proyectos Freelance con Deadlines y Ganancias
--------------------------------------------------------------------------------
Un desarrollador independiente recibe una lista de n propuestas de proyectos.
Cada proyecto i tarda exactamente 1 dia completo en realizarse, tiene una fecha
limite entera d_i >= 1 (debe completarse a mas tardar al finalizar el dia d_i)
y otorga una ganancia g_i > 0.

El desarrollador solo puede trabajar en a lo sumo un proyecto por dia
(comenzando el dia 1) y puede elegir que proyectos aceptar y cuales rechazar.

Implementar un algoritmo greedy que devuelva el conjunto de proyectos que debe
aceptar el desarrollador para maximizar su ganancia total, con una complejidad
temporal de O(n log n).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

Ejemplo: Para proyectos (deadline, ganancia) = [(2, 100), (1, 19), (2, 27),
(1, 25), (3, 15)], la ganancia optima es 142 aceptando los proyectos de ganancias
100, 27 y 15 (haciendo el de 27 el dia 1, el de 100 el dia 2, y el de 15 el
dia 3).


"""

"""
planteo:


"""