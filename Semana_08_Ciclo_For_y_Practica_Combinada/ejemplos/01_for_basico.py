#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 1: Ciclo for Básico
=============================

Demuestra cómo usar for con range().
"""

print("=== Ciclo for ===\n")

# Ejemplo 1: Contar de 0 a 4
print("Ejemplo 1: range(5)")
for i in range(5):
    print(i, end=" ")
print("\n")

# Ejemplo 2: Contar de 2 a 4
print("Ejemplo 2: range(2, 5)")
for i in range(2, 5):
    print(i, end=" ")
print("\n")

# Ejemplo 3: Contar de 0 a 10 de 2 en 2
print("Ejemplo 3: range(0, 11, 2)")
for i in range(0, 11, 2):
    print(i, end=" ")
print("\n\n")

# Ejemplo 4: Tabla de multiplicar
print("Ejemplo 4: Tabla del 5")
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

print()

# Ejemplo 5: Iterar sobre cadena
print("Ejemplo 5: Iterando sobre 'Python'")
for letra in "Python":
    print(letra, end=" ")
print()

