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


"""