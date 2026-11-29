"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 2] Planificacion de Servidores con Arranque y Limite Termico
--------------------------------------------------------------------------------
Una empresa de computacion en la nube debe cubrir una demanda computacional
durante un horizonte de n horas consecutivas. Para cada hora i (1 <= i <= n)
se conoce la demanda minima requerida D_i.

La empresa cuenta con m servidores distintos. Para cada servidor j (1 <= j <= m)
se conoce:
- C_j: la capacidad computacional que aporta por cada hora que este encendido.
- O_j: el costo operativo por mantenerlo encendido durante una hora.
- E_j: el costo fijo de encendido cada vez que el servidor pasa de estar apagado
  en la hora i-1 a estar encendido en la hora i. (En la hora 0 todos los
  servidores se encuentran apagados; si un servidor se enciende en la hora 1,
  tambien paga su costo E_j).

Ademas, por seguridad termica, ningun servidor puede permanecer encendido mas de
K horas consecutivas (con K constante entera positiva; es decir, si estuvo
encendido K horas seguidas, la siguiente hora debe apagarse obligatoriamente).

Implementar un modelo de programacion lineal que determine en que horas debe
estar encendido cada servidor para satisfacer toda la demanda minimizando el
costo total (operacion + encendidos). Indicar la cantidad de inecuaciones
definidas en el modelo.

"""

"""
planteo:


1. Datos y constantes

- n: entero que representa la cantidad de horas, n ∈ [1, n]
- D_i: demanda requerida para cada hora i
- m: numero entero que representa la cantidad de servidores distintos, m ∈ [1, m]
    ∀ j ∈ [1, m]
    - C_j: la capacidad computacional que aporta por cada hora j que este encendido.
    - O_j: el costo operativo por mantenerlo encendido durante una hora j.
    - E_j: el costo fijo de encendido cada vez que el servidor pasa de estar apagado en la hora i-1 a estar encendido en la hora i.
- K: Constante entera positiva que representa la cantidad de horas consecutivas que un servidor puede estar prendido.

2. Variables

tengo que saber en qué horas tiene que estar encendido cada servidor para satisfacer toda la demanda minimizando el costo total (op + enc)

- X_i_m : Variable binaria entera que reprsenta 1 si el servidor m esta encendido en la hora i, 0 en caso contrario.
- Y_m : Variable entera, que representa el valor de horas que estuvo encendido continuamente un servidor m.


3. Funcion Objetivo
. La idea es minimizar la cantidad de costo total que utilizo con cada servidor en todas las horas. si la maquina j fue elegida en la hora i, tengo que sumar su costo operativo  y el costo fijo de encendido.
      n  m
min ( ∑  ∑ (X_i_j . (O_j + E_j)))
     i=0 j=0


4. Restricciones

. Por cada hora i, la sumatoria de la capacidad computacional de todas las máquinas tiene que ser mayor igual a la demanda requerida. El modelo va a forzar que haya cierta cantidad de maquinas j elegidas, porque sino X_i_j vale 0 y no suma ningun C_j.
            m
∀i ∈ n,     ∑ (C_j . X_i_j) ≥ D_i
           j=0


. La sumatoria de horas contiguas que un servidor m este prendido, tiene que ser menor igual a K.
             n   n
∀j ∈ m,      ∑   ∑ x_i_j ≤ K
            i=0 i=0
no se como hacer para que cuente continuamente hasta que haya un 0 (que no se use una maquina), y se reinicie de vuelta el contador. If? big M? idk.

total de inecuaciones: |n| + |m| inecuaciones.
"""