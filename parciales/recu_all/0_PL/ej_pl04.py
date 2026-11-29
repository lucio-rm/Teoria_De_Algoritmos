"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 4] Centros Logisticos con Minimo Operativo
--------------------------------------------------------------------------------
Una empresa de logistica analiza abrir depositos regionales eligiendo entre m
ubicaciones candidatas para abastecer a n clientes.

Para cada ubicacion candidata j (1 <= j <= m) se conoce:
- F_j: costo fijo de apertura del deposito j.
- C_j: capacidad maxima de unidades que puede despachar el deposito j.
- L_j: volumen minimo operativo. Si el deposito j se abre, debe despachar al
    menos L_j unidades para justificar su estructura (si no se abre, despacha 0).

Para cada cliente i (1 <= i <= n) se conoce su demanda d_i > 0, la cual es
indivisible (debe ser abastecida integramente por un unico deposito abierto).
Atender al cliente i desde el deposito j tiene un costo de envio c_{i,j}.

Implementar un modelo de programacion lineal que determine que depositos abrir
y desde cual abastecer a cada cliente para minimizar el costo total (apertura +
envios). Procurar no agregar familias de restricciones redundantes si ya quedan
garantizadas por otras. Indicar la cantidad de inecuaciones definidas.



"""
"""
planteo:


1. Datos y constantes

- m : numero entero positivo, representa las ubicaciones candidatas para abastecer clientes
por cada ubicacion j∈[1, m]
    - F_j: costo fijo de apertura del deposito j
    - C_j: capacidad maxima de unidades que puede despachar el deposito j
    - L_j: volumen minimo operativo
- n : numero entero positivo, representa la cantidad de clientes a ser abastecidos.
por cada cliente i∈[1, n]
    - d_i: demanda > 0. tiene que ser abastecida por un solo deposito abierto
    - c_{i, j}: el costo e envio de atender al cliente i desde el deposito j

~ minimizar el costo total
~ decir qué depositos abrir y desde cuál abasteces al cliente


2. Variables

- X_i_j: variable binaria entera. i ∈ m, j ∈ n
Obtiene el valor 1 si el deposito i abastece al cliente j. 0 en caso contrario.
- Y_i: variable binaria entera. i ∈ m
Representa si el deposito i esta abierto (valor 1) o no (valor 0).
- A: variable entera positiva que representa el costo total.



3. Funcion Objetivo

min (A)


4. Restricciones
. La sumatoria de todos los depositos que esten abiertos, con el costo de apertura que llegó + el costo de envio para abastecer al cliente (si es que es), va a ser el costo total. 
    m            m  n
    ∑  Y_i.F_i + ∑  ∑ (X_i_j . c_{j, i})= A
   i=0          i=0 j=0
. Por cada cliente, su demanda va a tener que ser abastecida por un solo deposito.
        m
∀j∈n:   ∑ X_i_j = 1
       i=0
. Por cada cliente, el deposito elegido con su capacidad maxima para despachar tiene que ser mayorIgual a la demanda del cliente
        m
∀j∈n:   ∑ (X_i_j . C_i) ≥ d_j
       i=0
. Por cada deposito, la suma de las demandas cubiertas por ese deposito tiene que ser menor igual a la capacidad maxima (y mayor igual a la minima)
        n
∀i∈m:   ∑ (X_i_j . d_j) ≤ C_i
       j=0
        n
∀i∈m:   ∑ (X_i_j . d_i) ≥ L_j
       j=0


total de inecuaciones: |n| + |n| + |m| + |m| = 2|n| + 2|m| inecuaciones.
(#nota: la primer ecuacion (no inecuacion i guess), la cuento? yo tengo entendido que solo cuento las que tienen el: ∀. es correcto eso? o es algo mas complejo el saber cual contar y cuales no?)
"""