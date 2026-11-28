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


"""