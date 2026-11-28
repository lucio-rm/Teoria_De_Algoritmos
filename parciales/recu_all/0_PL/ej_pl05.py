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

"""