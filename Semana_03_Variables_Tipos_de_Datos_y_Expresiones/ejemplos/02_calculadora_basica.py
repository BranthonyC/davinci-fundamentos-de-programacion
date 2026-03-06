#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 2: Calculadora Básica
=============================

Solicita dos números y realiza operaciones aritméticas.
"""

print("=== Calculadora Básica ===\n")

# Obtener entrada del usuario
num1 = float(input("Primer número: "))
num2 = float(input("Segundo número: "))

print()

# Realizar operaciones
suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2
division = num1 / num2 if num2 != 0 else "Error: División entre cero"
modulo = int(num1) % int(num2) if int(num2) != 0 else "Error"
potencia = num1 ** num2

# Mostrar resultados
print(f"{num1} + {num2} = {suma}")
print(f"{num1} - {num2} = {resta}")
print(f"{num1} * {num2} = {multiplicacion}")
print(f"{num1} / {num2} = {division}")
print(f"{num1} % {num2} = {modulo}")
print(f"{num1} ** {num2} = {potencia}")

