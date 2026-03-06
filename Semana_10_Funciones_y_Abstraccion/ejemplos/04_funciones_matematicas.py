#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Biblioteca de Funciones Matemáticas - Semana 10

Colección de funciones matemáticas útiles.
Demuestra cómo construir una pequeña librería de utilidades.
"""

print("=" * 70)
print("BIBLIOTECA DE FUNCIONES MATEMÁTICAS")
print("=" * 70)
print()

# ============================================================================
# FUNCIONES BÁSICAS
# ============================================================================

def sumar(a, b):
    """Suma dos números"""
    return a + b

def restar(a, b):
    """Resta dos números"""
    return a - b

def multiplicar(a, b):
    """Multiplica dos números"""
    return a * b

def dividir(a, b):
    """Divide dos números (con validación)"""
    if b == 0:
        return None
    return a / b

# ============================================================================
# FUNCIONES AVANZADAS
# ============================================================================

def potencia(base, exponente):
    """Calcula base elevado a exponente"""
    return base ** exponente

def raiz_cuadrada(numero):
    """Calcula la raíz cuadrada"""
    if numero < 0:
        return None
    return numero ** 0.5

def valor_absoluto(numero):
    """Retorna el valor absoluto"""
    if numero < 0:
        return -numero
    return numero

def maximo(a, b):
    """Retorna el número mayor"""
    if a > b:
        return a
    return b

def minimo(a, b):
    """Retorna el número menor"""
    if a < b:
        return a
    return b

# ============================================================================
# FUNCIONES PARA PARES DE NÚMEROS
# ============================================================================

def es_par(numero):
    """Retorna True si es par"""
    return numero % 2 == 0

def es_impar(numero):
    """Retorna True si es impar"""
    return numero % 2 != 0

def es_positivo(numero):
    """Retorna True si es positivo"""
    return numero > 0

def es_negativo(numero):
    """Retorna True si es negativo"""
    return numero < 0

# ============================================================================
# FUNCIONES GEOMÉTRICAS
# ============================================================================

def area_triangulo(base, altura):
    """Calcula el área de un triángulo"""
    return (base * altura) / 2

def area_rectangulo(ancho, alto):
    """Calcula el área de un rectángulo"""
    return ancho * alto

def area_circulo(radio):
    """Calcula el área de un círculo"""
    return 3.14159 * (radio ** 2)

def perimetro_rectangulo(ancho, alto):
    """Calcula el perímetro de un rectángulo"""
    return 2 * (ancho + alto)

def perimetro_circulo(radio):
    """Calcula el perímetro de un círculo"""
    return 2 * 3.14159 * radio

def volumen_esfera(radio):
    """Calcula el volumen de una esfera"""
    return (4/3) * 3.14159 * (radio ** 3)

# ============================================================================
# FUNCIONES ESTADÍSTICAS
# ============================================================================

def promedio(numeros):
    """Calcula el promedio de una lista de números"""
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)

def suma_lista(numeros):
    """Suma todos los números de una lista"""
    suma = 0
    for num in numeros:
        suma = suma + num
    return suma

def contar_pares(numeros):
    """Cuenta cuántos números pares hay"""
    pares = 0
    for num in numeros:
        if es_par(num):
            pares = pares + 1
    return pares

def contar_impares(numeros):
    """Cuenta cuántos números impares hay"""
    impares = 0
    for num in numeros:
        if es_impar(num):
            impares = impares + 1
    return impares

# ============================================================================
# DEMOSTRACIÓN DE USO
# ============================================================================

print("OPERACIONES BÁSICAS")
print("-" * 70)
print(f"10 + 5 = {sumar(10, 5)}")
print(f"10 - 5 = {restar(10, 5)}")
print(f"10 × 5 = {multiplicar(10, 5)}")
print(f"10 ÷ 5 = {dividir(10, 5)}")
print()

print("OPERACIONES AVANZADAS")
print("-" * 70)
print(f"2^8 = {potencia(2, 8)}")
print(f"√16 = {raiz_cuadrada(16)}")
print(f"|-7| = {valor_absoluto(-7)}")
print(f"máximo(15, 8) = {maximo(15, 8)}")
print(f"mínimo(15, 8) = {minimo(15, 8)}")
print()

print("PRUEBAS DE PROPIEDADES")
print("-" * 70)
num_prueba = 12
print(f"{num_prueba} es par: {es_par(num_prueba)}")
print(f"{num_prueba} es impar: {es_impar(num_prueba)}")
print(f"{num_prueba} es positivo: {es_positivo(num_prueba)}")
print(f"{num_prueba} es negativo: {es_negativo(num_prueba)}")
print()

print("GEOMETRÍA")
print("-" * 70)
print(f"Área triángulo (base=5, altura=4): {area_triangulo(5, 4)}")
print(f"Área rectángulo (5×3): {area_rectangulo(5, 3)}")
print(f"Área círculo (radio=2): {area_circulo(2):.2f}")
print(f"Perímetro rectángulo (5×3): {perimetro_rectangulo(5, 3)}")
print(f"Perímetro círculo (radio=2): {perimetro_circulo(2):.2f}")
print(f"Volumen esfera (radio=3): {volumen_esfera(3):.2f}")
print()

print("ESTADÍSTICAS")
print("-" * 70)
numeros = [10, 5, 8, 12, 7, 14, 3]
print(f"Lista: {numeros}")
print(f"Suma: {suma_lista(numeros)}")
print(f"Promedio: {promedio(numeros):.2f}")
print(f"Pares: {contar_pares(numeros)}")
print(f"Impares: {contar_impares(numeros)}")
print()

print("USO INTERACTIVO")
print("-" * 70)
a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))

print(f"\nResultados:")
print(f"{a} + {b} = {sumar(a, b)}")
print(f"{a} - {b} = {restar(a, b)}")
print(f"{a} × {b} = {multiplicar(a, b)}")
resultado_div = dividir(a, b)
if resultado_div is not None:
    print(f"{a} ÷ {b} = {resultado_div}")
else:
    print(f"No se puede dividir por 0")
print(f"Mayor: {maximo(a, b)}")
print(f"Menor: {minimo(a, b)}")

print()
print("=" * 70)
print("FIN - Biblioteca de funciones matemáticas")
print("=" * 70)

