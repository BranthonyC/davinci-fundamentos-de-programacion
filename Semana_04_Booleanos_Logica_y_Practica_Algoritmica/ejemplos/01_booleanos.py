#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 1: Expresiones Booleanas
=================================

Demuestra operadores de comparación y booleanos.
"""

print("=== Expresiones Booleanas ===\n")

# Operadores de comparación
print("OPERADORES DE COMPARACIÓN:")
print(f"5 == 5: {5 == 5}")    # True
print(f"5 != 3: {5 != 3}")    # True
print(f"5 < 10: {5 < 10}")    # True
print(f"5 > 3: {5 > 3}")      # True
print(f"5 <= 5: {5 <= 5}")    # True
print(f"5 >= 3: {5 >= 3}")    # True
print()

# Operadores lógicos
print("OPERADORES LÓGICOS:")
print(f"True and True: {True and True}")      # True
print(f"True and False: {True and False}")    # False
print(f"True or False: {True or False}")      # True
print(f"False or False: {False or False}")    # False
print(f"not True: {not True}")                # False
print(f"not False: {not False}")              # True
print()

# Expresiones compuestas
print("EXPRESIONES COMPUESTAS:")
a = 5
b = 10
print(f"(a > 3) and (b < 20): {(a > 3) and (b < 20)}")  # True
print(f"(a > 10) or (b == 10): {(a > 10) or (b == 10)}")  # True
print(f"not (a > 10): {not (a > 10)}")  # True

