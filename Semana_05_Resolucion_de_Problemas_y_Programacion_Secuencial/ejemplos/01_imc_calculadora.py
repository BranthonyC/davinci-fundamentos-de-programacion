#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 1: Calculadora de IMC
==============================

Calcula el Índice de Masa Corporal y categoriza.
"""

print("=== Calculadora de IMC ===\n")

# Entrada
peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

print()

# Proceso
imc = peso / (altura ** 2)

# Categoría
if imc < 18.5:
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"

# Salida
print(f"Tu IMC: {imc:.2f}")
print(f"Categoría: {categoria}")

