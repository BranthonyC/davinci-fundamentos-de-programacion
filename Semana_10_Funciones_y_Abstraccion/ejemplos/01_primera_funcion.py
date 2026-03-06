#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Primeras Funciones en Python - Semana 10

Demuestra:
- Definición básica de funciones
- Funciones sin parámetros
- Funciones con parámetros
- Funciones con retorno
"""

print("=" * 70)
print("PRIMERAS FUNCIONES EN PYTHON")
print("=" * 70)
print()

# ============================================================================
# FUNCIÓN 1: Sin parámetros, sin retorno
# ============================================================================
print("1. Función: Saludar (sin parámetros)")
print("-" * 70)

def saludar():
    """Imprime un saludo"""
    print("¡Hola, bienvenido!")

saludar()
print()

# ============================================================================
# FUNCIÓN 2: Con parámetro, sin retorno
# ============================================================================
print("2. Función: Saludar personalizado")
print("-" * 70)

def saludar_persona(nombre):
    """Saluda a una persona específica"""
    print(f"¡Hola, {nombre}!")

saludar_persona("Carlos")
saludar_persona("María")
saludar_persona("Juan")
print()

# ============================================================================
# FUNCIÓN 3: Sin parámetros, con retorno
# ============================================================================
print("3. Función: Obtener mensaje (con retorno)")
print("-" * 70)

def obtener_bienvenida():
    """Devuelve un mensaje de bienvenida"""
    return "Bienvenido al curso de Python"

mensaje = obtener_bienvenida()
print(mensaje)
print()

# ============================================================================
# FUNCIÓN 4: Con parámetro y retorno
# ============================================================================
print("4. Función: Sumar dos números")
print("-" * 70)

def sumar(a, b):
    """Suma dos números y devuelve el resultado"""
    resultado = a + b
    return resultado

suma = sumar(5, 3)
print(f"5 + 3 = {suma}")

suma2 = sumar(10, 20)
print(f"10 + 20 = {suma2}")
print()

# ============================================================================
# FUNCIÓN 5: Multiplicar
# ============================================================================
print("5. Función: Multiplicar")
print("-" * 70)

def multiplicar(x, y):
    """Multiplica dos números"""
    return x * y

print(f"4 * 7 = {multiplicar(4, 7)}")
print(f"5 * 8 = {multiplicar(5, 8)}")
print()

# ============================================================================
# FUNCIÓN 6: Elevar al cuadrado
# ============================================================================
print("6. Función: Elevar al cuadrado")
print("-" * 70)

def cuadrado(numero):
    """Devuelve el cuadrado de un número"""
    return numero ** 2

print(f"3² = {cuadrado(3)}")
print(f"5² = {cuadrado(5)}")
print(f"10² = {cuadrado(10)}")
print()

# ============================================================================
# FUNCIÓN 7: Convertir Celsius a Fahrenheit
# ============================================================================
print("7. Función: Conversión de temperatura")
print("-" * 70)

def celsius_a_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit"""
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

print(f"0°C = {celsius_a_fahrenheit(0):.2f}°F")
print(f"25°C = {celsius_a_fahrenheit(25):.2f}°F")
print(f"100°C = {celsius_a_fahrenheit(100):.2f}°F")
print()

# ============================================================================
# FUNCIÓN 8: Calcular área de un rectángulo
# ============================================================================
print("8. Función: Área de rectángulo")
print("-" * 70)

def area_rectangulo(ancho, alto):
    """Calcula el área de un rectángulo"""
    return ancho * alto

area = area_rectangulo(5, 3)
print(f"Área de rectángulo (5 x 3) = {area} unidades²")
print()

# ============================================================================
# FUNCIÓN 9: Calcular perímetro de un rectángulo
# ============================================================================
print("9. Función: Perímetro de rectángulo")
print("-" * 70)

def perimetro_rectangulo(ancho, alto):
    """Calcula el perímetro de un rectángulo"""
    return 2 * (ancho + alto)

perim = perimetro_rectangulo(5, 3)
print(f"Perímetro de rectángulo (5 x 3) = {perim} unidades")
print()

# ============================================================================
# FUNCIÓN 10: Calcular volumen de una caja
# ============================================================================
print("10. Función: Volumen de una caja")
print("-" * 70)

def volumen_caja(largo, ancho, alto):
    """Calcula el volumen de una caja"""
    return largo * ancho * alto

vol = volumen_caja(5, 4, 3)
print(f"Volumen de caja (5 x 4 x 3) = {vol} unidades³")
print()

# ============================================================================
# PROGRAMA INTERACTIVO: Usar varias funciones
# ============================================================================
print("11. Programa interactivo: Calculadora de figuras geométricas")
print("-" * 70)

num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))

print(f"\nResultados:")
print(f"Suma: {num1} + {num2} = {sumar(num1, num2)}")
print(f"Multiplicación: {num1} × {num2} = {multiplicar(num1, num2)}")
print(f"Área (si son lados): {area_rectangulo(num1, num2)}")
print(f"Perímetro (si son lados): {perimetro_rectangulo(num1, num2)}")

print()
print("=" * 70)
print("FIN - Ahora ya sabes hacer funciones básicas!")
print("=" * 70)

