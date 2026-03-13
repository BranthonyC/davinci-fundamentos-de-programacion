#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 6: Conversor de Temperatura
====================================

Conceptos: input, parseo (float), condicionales anidadas, fórmulas aritméticas.
Diagrama asociado: diagramas/temperatura_flujo.mmd
"""

print("=== Conversor de Temperatura ===\n")

temp = float(input("Ingrese la temperatura: "))
unidad = input("Ingrese la unidad (C o F): ").upper()

if unidad == "C":
    resultado = temp * 9 / 5 + 32
    print(f"{temp}°C = {resultado:.2f}°F")
elif unidad == "F":
    resultado = (temp - 32) * 5 / 9
    print(f"{temp}°F = {resultado:.2f}°C")
else:
    print("Error: unidad no válida. Use C o F.")
