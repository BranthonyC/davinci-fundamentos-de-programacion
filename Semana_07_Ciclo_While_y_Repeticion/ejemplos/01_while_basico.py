#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 1: Ciclo while Básico
=============================

Demuestra cómo funciona un ciclo while.
"""

print("=== Ciclo while ===\n")

# Ejemplo 1: Contador simple
print("Ejemplo 1: Contador de 1 a 5")
contador = 1
while contador <= 5:
    print(f"Contador: {contador}")
    contador = contador + 1

print()

# Ejemplo 2: Suma acumulada
print("Ejemplo 2: Suma de 1 a 5")
suma = 0
numero = 1

while numero <= 5:
    suma = suma + numero
    numero = numero + 1

print(f"Suma: {suma}")

print()

# Ejemplo 3: Entrada hasta obtener número válido
print("Ejemplo 3: Validación de entrada")
edad = -1

while edad < 0 or edad > 150:
    edad = int(input("Ingresa edad (0-150): "))

print(f"Edad válida: {edad}")

