"""


--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 3] Minima Cantidad de Caminos Disjuntos en un Arbol
--------------------------------------------------------------------------------
Dado un grafo no dirigido que es un arbol T = (V, E), se desea descomponer el
conjunto de vertices V en la menor cantidad posible de caminos simples disjuntos
en vertices, de tal forma que todo vertice de T pertenezca a exactamente uno de
los caminos elegidos. (Notar que un unico vertice aislado cuenta como un camino
valido de longitud 0).

Implementar un algoritmo greedy que reciba el arbol T y devuelva la cantidad
minima de caminos simples disjuntos en vertices necesarios para cubrir todos los
vertices del arbol (y/o los caminos conformados).

Indicar y justificar la complejidad del algoritmo (el analisis debe estar
completo en funcion de V). Justificar por que es un algoritmo Greedy. ¿El
algoritmo da siempre la solucion optima? Si lo hace, justificar; si no, dar un
contraejemplo.

Ejemplo:
- En un arbol estrella con centro C y 4 hojas (H1, H2, H3, H4), el optimo son 3
  caminos: por ejemplo [H1, C, H2], [H3] y [H4].
- En un arbol que es una linea de 5 vertices, el optimo es 1 camino.


"""

"""
planteo:


"""