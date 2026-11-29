"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 3] Guardias Equitativas con Incompatibilidades
--------------------------------------------------------------------------------
Un hospital debe distribuir n tareas medicas entre m medicos durante una semana.
Cada tarea i tiene una duracion d_i (en horas) y debe ser asignada a exactamente
un medico.

Se dispone de la siguiente informacion adicional:
- No todos los medicos estan capacitados para todas las tareas: para cada medico
  k se conoce el conjunto P_k de tareas que puede realizar.
- Existen pares de tareas incompatibles (por ejemplo, por superponerse en el
  horario): se recibe una lista I de pares (i, j) tales que la tarea i y la
  tarea j no pueden ser asignadas al mismo medico.

La direccion del hospital busca minimizar la carga horaria del medico que mas
horas trabaje. Adicionalmente, por convenio gremial, la diferencia entre las
horas asignadas al medico que mas trabaja y las horas asignadas al medico que
menos trabaja no puede superar un umbral constante U.

Implementar un modelo de programacion lineal que obtenga una asignacion valida
cumpliendo todas las restricciones y el objetivo planteado. Indicar la cantidad
de inecuaciones definidas en el modelo.


"""
"""
planteo:


1. Datos y constantes

- n: numero entero, representando la cantidad de tareas
- m: numero entero, representando la cantidad de medicos
cada tarea:
    - d_i: numero entero, duracion (en horas)
    - solo tiene que ser asignada a uno medico.
    - I: lista de pares(i, j) tales que la tarea i y la tarea j no pueden ser asignadas al mismo medico.
cada medico:
    - P_k: para cada medico k, P_k es el conjunto de tareas que puede realizar.
- U: numero entero positivo, representa que  entre el medico que mas trabaja y el que menos, no puede tener una diferencia U

~ minimizar la carga horaria del medico que mas horas trabaje.

2. Variables

- X_i_j: variable binaria entera. i ∈ n, j ∈ m
Representa si el medico j trabaja en la hora i, la variable vale 1. En caso contrario, 0
- A: varaible entera, va a representar las horas el medico que más trabaje 
- B: varaible entera, va a representar las horas va a representar el medico que menos trabaje

3. Funcion Objetivo
minimizar la cantidad de horas que trabaja el medico que mas horas trabaja
min A


4. Restricciones
. Por cada tarea, tiene que estar asignada a uno solo medico.
            m
∀i ∈ n,     ∑ X_i_j = 1
           j=0
. Por cada par i, j de la lista de pares, no pueden estar asignadas al mismo medico. (pueden no estar asignadas ningunas a ese (que las dos valgan 0))
                m
∀ (i, j) ∈ I,   ∑ X_i_l + X_j_l ≤ 1
               l=0
. Por cada tarea i, tiene que estar en el conjunto de tareas que el medico j pueda realizar. (no se como decir el if i not in P_k)
                        n
∀k ∈ m,     ∑ (X_i_k) = ∑ (X_j_k)
           i∈P_k       j=0
se me ocurrio asi. la sumatoria de las tareas del conjunto que puedo realizar con el medico k, tiene que ser si o si igual a el total de tareas existentes. no tiene que ser distinto.

. y eso, incheqeuable. no se si solo poner max o ponerlo asi.
maximo(∀j ∈ m, ∑ X_i_j) = A
minimo(∀j ∈ m, ∑ X_i_j) = B
A - B ≥ U


total de inecuaciones (voy a contar los iguales (=), no creo que este bien. pero tiene uqe tener peso alguno).
total: |n| + |I| + |m| + 2|m| = |n| + |I| + 3|m| .inecuaciones. (es el minimo ¿?)
"""
