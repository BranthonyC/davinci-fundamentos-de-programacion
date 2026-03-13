#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 5: Calculadora de Descuento
====================================

Conceptos: input, parseo (float), condicional, operaciones aritméticas.
Diagrama asociado: diagramas/descuento_flujo.mmd
"""

print("=== Calculadora de Descuento ===\n")

precio = float(input("Ingrese el precio del producto: "))

if precio >= 100:
    descuento = precio * 0.15
    print("Descuento aplicado: 15%")
else:
    descuento = precio * 0.05
    print("Descuento aplicado: 5%")

total = precio - descuento

print(f"Precio original: ${precio:.2f}")
print(f"Descuento: ${descuento:.2f}")
print(f"Total a pagar: ${total:.2f}")
