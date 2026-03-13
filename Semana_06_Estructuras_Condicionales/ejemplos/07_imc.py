#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 7: Calculadora de IMC
==============================

Conceptos: múltiples inputs, parseo (float), operador **, condicionales encadenadas.
Diagrama asociado: diagramas/imc_flujo.mmd
"""

print("=== Calculadora de IMC ===\n")

peso = float(input("Ingrese su peso en kg: "))
estatura = float(input("Ingrese su estatura en metros: "))

imc = peso / estatura ** 2

if imc < 18.5:
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"

print(f"\nSu IMC es: {imc:.2f}")
print(f"Categoría: {categoria}")
