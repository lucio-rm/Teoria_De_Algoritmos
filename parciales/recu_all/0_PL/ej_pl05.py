"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 5] Ubicacion de Estaciones de Control en una Ruta
--------------------------------------------------------------------------------
A lo largo de una ruta recta hay n sensores ubicados en posiciones reales
conocidas p_1 < p_2 < ... < p_n (en kilometros).

Se desean instalar exactamente k estaciones de control (con k < n, constante)
en posiciones reales u_1, u_2, ..., u_k a eleccion dentro del tramo [p_1, p_n].
Cada sensor i debe conectarse por cable a exactamente una estacion de control j,
y la longitud de cable necesaria para esa conexion es la distancia |p_i - u_j|.

Implementar un modelo de programacion lineal que determine donde ubicar las k
estaciones de control y a que estacion conectar cada sensor, de forma de
minimizar la suma total de cable utilizado.

IMPORTANTE: El operador modulo (valor absoluto) NO es un operador lineal, y
tampoco esta permitido multiplicar variables entre si. Si el modelo incluye
operaciones no lineales, el ejercicio estara automaticamente Mal (M). Indicar
la cantidad de inecuaciones definidas en el modelo.

"""
"""
planteo:

1. Datos y Constantes

- n: la cantidad de sensores 
    - p_n: la cantidad de posiciones conocidas en donde estan ubicados los sensores (p_i < p_2 < ... < p_n (en km))
cada senstor i:
    - tiene que conectarse por cable a una estacion de control j
    - la longitud del cable es la distancia [p_i - u_j]
- k: cantidad de estaciones de control
    - u_k: la cantidad de posiciones reales en las que se quieren instalar las estaciones (dentro del tramo [p_1, p_n]

~ saber donde ubicar las k estaciones, y a que estacion conectar cada sensor
~ minimizar la suma total de cable utilizado


2. Variables

- X_i_j: variable binaria entera. i ∈ n, j ∈ k
Representa si el sensor i esta conectado con la estacion j. Valor 1 en ese caso, 0 en caso contrario.

- A_i_j: variable entera positiva. va a representar la distancia del cable entre cada estacion--sensor. i ∈ n, j ∈ k.


3. Funcion Objetivo
. Por cada estacion, sumo las distancias que estan conectadas a los sensores (las que no tienen valor 0). y minimizo esa selección.
      k   n
min ( ∑   ∑ A_i_j )
     j=0 i=0



4. Restricciones

∀ A_i_j ∈ [0, inf] (#nota: no se si esto falta aclararlo. pero por las dudas.)


. Todos los sensores tienen que estar conectados.
      k   n
    ( ∑   ∑ X_i_j ) ≥ n
     j=0 i=0
. No puede haber más de una estacion conectada con un sensor.
        k
∀i∈n,   ∑ X_i_j = 1
       j=0
. Si el sensor i esta conectado a la estacion j, calculo su distancia y se la aplico a ese mismo A_i_j
      k   n
    ( ∑   ∑ (X_i_j . (p_i - u_j)) ) = A_i_j
     j=0 i=0


total de inecuaciones: |n| inecuaciones.

(#nota: again, misma question. tendría que importar todas las sumatorias que estoy haciendo. sino no tiene ningun puto sentido)
(#sigo: y , en el parcial, seguramente me tomen las que tengan un '=', no?)
"""