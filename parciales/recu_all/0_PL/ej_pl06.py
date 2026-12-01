"""
--------------------------------------------------------------------------------
[EJERCICIO 6] Corte Maximo Ponderado (Max-Cut)
--------------------------------------------------------------------------------
El problema de Max-Cut (NP-Completo) se define de la siguiente manera: dado un
grafo no dirigido G = (V, E) donde cada arista e = (u, v) tiene un peso positivo
w(e), se desea particionar el conjunto de vertices V en dos subconjuntos
disjuntos A y B (con A U B = V) de forma de maximizar la suma de los pesos de
las aristas que "cruzan" el corte (es decir, aquellas aristas que tienen un
extremo en A y el otro extremo en B).

Implementar un modelo de programacion lineal que resuelva Max-Cut. Indicar la
cantidad de inecuaciones definidas en el modelo en funcion de |V| y |E|.

Ejemplo: Si G es un triangulo con vertices {1, 2, 3} y todas las aristas de
peso 10, al elegir A = {1} y B = {2, 3} cruzan el corte las aristas (1,2) y
(1,3), logrando el optimo de peso 20.

"""
"""
planteo:


"""
