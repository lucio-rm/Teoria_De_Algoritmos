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

"""