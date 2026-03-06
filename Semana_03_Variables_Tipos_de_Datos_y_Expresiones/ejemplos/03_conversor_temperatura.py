#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 3: Conversor de Temperatura
====================================

Convierte entre Celsius y Fahrenheit.
"""

print("=== Conversor de Temperatura ===\n")

# Obtener temperatura en Celsius
celsius = float(input("Temperatura en Celsius: "))

# Convertir a Fahrenheit
fahrenheit = (celsius * 9/5) + 32

# Convertir a Kelvin
kelvin = celsius + 273.15

# Mostrar resultados
print(f"\n{celsius}°C es igual a:")
print(f"  {fahrenheit:.2f}°F (Fahrenheit)")
print(f"  {kelvin:.2f}K (Kelvin)")

