#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 1: Algoritmo - Encontrar el Mayor de 3 Números
========================================================

Problema: Dados tres números, encontrar cuál es el mayor.

Pseudocódigo:
  ALGORITMO EncontrarMayor
    LEER a, b, c
    mayor = a
    SI b > mayor ENTONCES mayor = b
    SI c > mayor ENTONCES mayor = c
    ESCRIBIR mayor
  FIN

Implementación en Python:
"""

print("=== Encontrar el Mayor de 3 Números ===")
print()

# Fase 1: Obtener entrada
num1 = int(input("Ingresa el primer número: "))
num2 = int(input("Ingresa el segundo número: "))
num3 = int(input("Ingresa el tercer número: "))

# Fase 2: Procesar (algoritmo)
mayor = num1

if num2 > mayor:
    mayor = num2

if num3 > mayor:
    mayor = num3

# Fase 3: Mostrar resultado
print()
print(f"El número mayor es: {mayor}")

