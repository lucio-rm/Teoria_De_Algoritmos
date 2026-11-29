"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 1] Coloreo con Conflictos Minimos (K-Coloreo Relajado)
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E) y un entero positivo C (constante), se
desea pintar cada vertice del grafo con exactamente uno de los C colores
disponibles.

Como no siempre es posible lograr un coloreo propio con C colores, se permite
que existan aristas "en conflicto" (es decir, aristas cuyos dos extremos queden
pintados del mismo color). Sin embargo, queremos que la cantidad total de
aristas en conflicto sea la minima posible.

Implementar un modelo de programacion lineal que resuelva este problema.
Indicar la cantidad de inecuaciones definidas en el modelo en funcion de |V|,
|E| y C.

Ejemplo: Si G es un triangulo (K3) y C = 2, no existe un 2-coloreo propio, pero
el optimo tiene exactamente 1 arista en conflicto (por ejemplo, dos vertices de
color 1 y uno de color 2).


"""
"""
planteo:

1. Datos y Constantes:

- grafo G = (V, E)
- constante entera C

2. Variables:

- V_{i}{c} = variable binaria entera ∈ [0, 1], i ∈ V, c ∈ C
la cual va a valer 1 si el vertice i lo pude colorear con el color C, 0 en caso contrario.

- X_{i} = variable entera ∈ N⁺, i ∈ V
va a representar la cantidad de "relajaciones", permisos de conflictos que dejé pasar para el vertice i.


3. Funcion Objetivo:

min ( ∑ X_{i} )
     i∈V
El objetivo va a ser minimizar la cantidad total de aristas en conflicto.


4. Restricciones:
En mi vertice i con todos sus adyacentes:
- PUEDEN elegirse uno y otro si:
    - si son distinto color existente (c y c+1 ∀ c+1 ≤ C)
    - si la relajacion lo permite

por cada vertice del grafo, la suma de ese mismo con los adyacentes que tengan el mismo color, tienen que estar ligados a la cantidad de relajaciones. que la idea posterior va a ser minimizarlo.
∀i∈V, ∀c∈C   V_{i}{c} + ∑ V_{w}{c} ≤ X_{i}


ahora, por cada vertice del grafo y la suma de sus adyacentes, por un vertice i con un color C, la suma de todos sus adyacentes con cualquier color ∈ C, tienen que poder ser coloreados/elegidos. Eso significa que la suma de un vertice i con un color c y sus adyacentes con otros colores, tiene que ser a lo sumo igual a la cantidad de adyacentes + 1.
                                   C
∀i∈V, ∀c∈C,     V_{i}{c} +    ∑    ∑   (V_{w}{c'}) ≥ |len(ady)| + 1 
                          w∈ady(i) c'=0


total de inecuaciones = |V| + |C| + |V| + |C| = 2|V| + 2|C| inecuaciones.
"""
