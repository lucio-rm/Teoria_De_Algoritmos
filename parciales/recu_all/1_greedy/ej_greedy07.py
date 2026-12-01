"""
--------------------------------------------------------------------------------
[GREEDY T2 - EJERCICIO 7] Vigilancia de Tuneles sin Ciclos (Vertex Cover en Arbol)
--------------------------------------------------------------------------------
Una mina subterranea esta modelada como un grafo no dirigido que es un arbol
T = (V, E), donde los vertices son intersecciones y las aristas son tuneles.
Se desea instalar la menor cantidad posible de camaras de seguridad en las
intersecciones (vertices) de tal forma que todos los tuneles (aristas) queden
vigilados (un tunel queda vigilado si al menos uno de sus dos extremos tiene
una camara).

Implementar un algoritmo greedy que obtenga el conjunto minimo de intersecciones
donde colocar camaras en tiempo O(V).

Indicar y justificar la complejidad del algoritmo (el analisis debe estar
completo en funcion de V). Justificar por que es un algoritmo Greedy. ¿El
algoritmo da siempre la solucion optima? Justificar.

Ejemplo: Si T es un camino A - B - C - D, el optimo tiene 2 camaras (por ej.
en B y C, o en B y D). Si T es una estrella con centro R y 5 hojas, el optimo
es 1 camara en R.

"""

"""
planteo:


"""