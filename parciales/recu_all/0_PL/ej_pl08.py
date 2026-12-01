"""
--------------------------------------------------------------------------------
[EJERCICIO 8] Interval Scheduling en M Aulas Equilibradas
--------------------------------------------------------------------------------
Consideremos una variante del problema de Interval Scheduling visto en clase.
Tenemos un conjunto de n charlas (cada charla i tiene un horario de inicio s_i,
un horario de fin f_i y una duracion d_i = f_i - s_i) y exactamente m aulas
disponibles para dictarlas.

A diferencia de la version clasica, aqui se deben dictar TODAS las charlas,
asignando cada charla a exactamente un aula de modo que en una misma aula no
haya dos charlas que se solapen. Pueden asumir que existe una funcion
solapamientos(i) que devuelve el conjunto de charlas que se solapan con la
charla i, y pueden usarla en el modelo.

El objetivo es minimizar el tiempo total de ocupacion (suma de duraciones de
las charlas asignadas) del aula que mas tiempo quede ocupada. Ademas, para no
sobrecargar el mantenimiento de un aula respecto de otra, la diferencia entre
el tiempo total de ocupacion del aula mas usada y el del aula menos usada no
puede superar una constante U.

Implementar un modelo de programacion lineal que resuelva este problema.
Indicar la cantidad de inecuaciones definidas en el modelo.

"""
"""
planteo:


"""
