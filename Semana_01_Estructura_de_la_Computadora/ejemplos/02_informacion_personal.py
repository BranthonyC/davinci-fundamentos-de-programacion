#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 2: Información Personal
=================================

Este programa:
  1. Pide tu nombre
  2. Pide tu edad
  3. Calcula el año de tu próximo cumpleaños
  4. Te saluda de manera personalizada

Conceptos introducidos:
  - input(): función para leer entrada del usuario
  - Variables: guardar información
  - Strings: texto
  - Integers: números enteros
  - Aritmética: operaciones matemáticas
  
Ejecución:
  python 02_informacion_personal.py
"""

# Obtener información del usuario
print("=== Programa de Información Personal ===")
print()  # Línea vacía para legibilidad

nombre = input("¿Cuál es tu nombre? ")
edad = input("¿Cuál es tu edad? ")

# Convertir edad a número (input siempre retorna texto)
edad = int(edad)

# Calcular próximo cumpleaños
proximo_cumpleaños = int(edad) + 1

# Mostrar resultado
print()
print(f"¡Hola, {nombre}!")
print(f"Tienes {edad} años.")
print(f"El próximo año tendrás {proximo_cumpleaños} años.")

# Mensaje final
print()
print("¡Gracias por usar este programa!")

