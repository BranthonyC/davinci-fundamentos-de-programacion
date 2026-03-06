#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 2: Algoritmo - Cálculo de Cambio
==========================================

Problema: Calcular el cambio que debe recibir un cliente en una tienda.

Entrada: Costo del artículo, monto pagado
Salida: Cantidad de cambio

Casos especiales:
- Si el pago es insuficiente, mostrar error
- Mostrar resultado con 2 decimales
"""

print("=== Calculadora de Cambio ===")
print()

# Obtener entrada
costo = float(input("Costo del artículo: $"))
monto_pagado = float(input("Monto pagado: $"))

print()

# Procesar
if monto_pagado < costo:
    print("ERROR: El monto pagado es insuficiente")
    print(f"Falta: ${costo - monto_pagado:.2f}")
else:
    cambio = monto_pagado - costo
    print(f"Cambio a devolver: ${cambio:.2f}")
    
print()

