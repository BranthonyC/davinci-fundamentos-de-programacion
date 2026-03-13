#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 8: Calculadora de Calificación Final
==============================================

Conceptos: múltiples inputs, parseo (float), promedio, condicionales encadenadas.
Diagrama asociado: diagramas/calificacion_flujo.mmd
"""

print("=== Calculadora de Calificación Final ===\n")

n1 = float(input("Ingrese la nota 1: "))
n2 = float(input("Ingrese la nota 2: "))
n3 = float(input("Ingrese la nota 3: "))

promedio = (n1 + n2 + n3) / 3

if promedio >= 90:
    letra = "A"
    mensaje = "Excelente"
elif promedio >= 80:
    letra = "B"
    mensaje = "Bueno"
elif promedio >= 70:
    letra = "C"
    mensaje = "Regular"
elif promedio >= 60:
    letra = "D"
    mensaje = "Suficiente"
else:
    letra = "F"
    mensaje = "Reprobado"

print(f"\nPromedio: {promedio:.2f}")
print(f"Calificación: {letra} - {mensaje}")
