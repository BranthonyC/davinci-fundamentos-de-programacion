#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 1: Estructuras Condicionales Básicas
=============================================

Demuestra if, if-else, if-elif-else.
"""

print("=== Condicionales Básicas ===\n")

# Ejemplo 1: if simple
edad = 25
if edad >= 18:
    print("Eres mayor de edad")

print()

# Ejemplo 2: if-else
nota = 70
if nota >= 60:
    print("Aprobaste")
else:
    print("Reprobaste")

print()

# Ejemplo 3: if-elif-else
hora = 14

if hora < 12:
    saludo = "Buenos días"
elif hora < 18:
    saludo = "Buenas tardes"
else:
    saludo = "Buenas noches"

print(saludo)

