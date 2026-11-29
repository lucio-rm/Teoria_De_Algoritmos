"""
--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 2] Camaras de Seguridad en el Perimetro
--------------------------------------------------------------------------------
Se necesita monitorear en forma continua un corredor recto que va desde la
posicion 0 hasta la posicion L (con L > 0). Se cuenta con una lista de n camaras
disponibles, donde cada camara i cubre el intervalo cerrado [a_i, b_i] del
corredor (con a_i <= b_i).

Implementar un algoritmo greedy que seleccione la menor cantidad posible de
camaras tales que su union cubra por completo el segmento [0, L]. Si no es
posible cubrir todo el segmento [0, L], el algoritmo debe devolver None (o lista
vacia).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

Ejemplo: Con L = 10 y camaras [(0, 4), (2, 8), (3, 5), (7, 10), (0, 2)], la
solucion optima usa 3 camaras: (0, 4), (2, 8) y (7, 10).


"""

"""
planteo:


"""