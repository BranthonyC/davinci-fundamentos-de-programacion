#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa Completo de Repaso - Semana 09
Demuestra todos los conceptos aprendidos en las primeras 8 semanas.

Conceptos cubiertos:
- Variables y tipos de datos
- Operadores aritméticos
- Condicionales
- Bucles while y for
- Input/Output
"""

print("=" * 60)
print("PROGRAMA COMPLETO DE REPASO - SEMANA 09")
print("=" * 60)
print()

# ============================================================================
# PARTE 1: VARIABLES Y TIPOS DE DATOS
# ============================================================================
print("PARTE 1: VARIABLES Y TIPOS DE DATOS")
print("-" * 60)

# Crear variables de diferentes tipos
nombre = "Carlos"
edad = 20
altura = 1.75
es_estudiante = True

print(f"Nombre: {nombre} (tipo: {type(nombre).__name__})")
print(f"Edad: {edad} (tipo: {type(edad).__name__})")
print(f"Altura: {altura} m (tipo: {type(altura).__name__})")
print(f"Estudiante: {es_estudiante} (tipo: {type(es_estudiante).__name__})")
print()

# Conversión de tipos
numero_texto = "123"
numero_int = int(numero_texto)
numero_float = float(numero_int)
numero_str = str(numero_float)

print(f"Conversión: '{numero_texto}' → {numero_int} → {numero_float} → '{numero_str}'")
print()

# ============================================================================
# PARTE 2: OPERADORES ARITMÉTICOS
# ============================================================================
print("PARTE 2: OPERADORES ARITMÉTICOS")
print("-" * 60)

a = 15
b = 4

print(f"a = {a}, b = {b}")
print(f"a + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")
print(f"a / b = {a / b:.2f}")
print(f"a // b = {a // b} (división entera)")
print(f"a % b = {a % b} (módulo/resto)")
print(f"a ** b = {a ** b} (potencia)")
print()

# ============================================================================
# PARTE 3: COMPARACIONES Y LÓGICA
# ============================================================================
print("PARTE 3: COMPARACIONES Y LÓGICA")
print("-" * 60)

numero = 42

print(f"numero = {numero}")
print(f"numero == 42: {numero == 42}")
print(f"numero != 42: {numero != 42}")
print(f"numero > 40: {numero > 40}")
print(f"numero < 50: {numero < 50}")
print(f"numero >= 42: {numero >= 42}")

# Operadores lógicos
es_adulto = numero >= 18
tiene_documento = True
puede_votar = es_adulto and tiene_documento

print()
print(f"es_adulto (>= 18): {es_adulto}")
print(f"tiene_documento: {tiene_documento}")
print(f"puede_votar (and): {puede_votar}")
print()

# ============================================================================
# PARTE 4: CONDICIONALES
# ============================================================================
print("PARTE 4: CONDICIONALES (if/elif/else)")
print("-" * 60)

# Calificación basada en puntos
puntos = 87

if puntos >= 90:
    calificacion = "A"
elif puntos >= 80:
    calificacion = "B"
elif puntos >= 70:
    calificacion = "C"
elif puntos >= 60:
    calificacion = "D"
else:
    calificacion = "F"

print(f"Puntos: {puntos}")
print(f"Calificación: {calificacion}")
print()

# Categoría de edad
edad = 25

if edad < 13:
    categoria = "Niño"
elif edad < 18:
    categoria = "Adolescente"
elif edad < 65:
    categoria = "Adulto"
else:
    categoria = "Adulto Mayor"

print(f"Edad: {edad}")
print(f"Categoría: {categoria}")
print()

# ============================================================================
# PARTE 5: BUCLE WHILE
# ============================================================================
print("PARTE 5: BUCLE WHILE")
print("-" * 60)

# Contar del 1 al 5
print("Conteo del 1 al 5:")
contador = 1
while contador <= 5:
    print(f"  Contador: {contador}")
    contador = contador + 1

print()

# Suma de números
print("Suma de números del 1 al 10:")
suma = 0
numero = 1
while numero <= 10:
    suma = suma + numero
    numero = numero + 1
print(f"  Suma: {suma}")
print()

# ============================================================================
# PARTE 6: BUCLE FOR
# ============================================================================
print("PARTE 6: BUCLE FOR")
print("-" * 60)

# Números del 1 al 5
print("Números del 1 al 5:")
for i in range(1, 6):
    print(f"  Número: {i}")

print()

# Tabla de multiplicar
print("Tabla del 3:")
numero = 3
for i in range(1, 11):
    resultado = numero * i
    print(f"  {numero} x {i} = {resultado}")

print()

# Iterar sobre una lista
print("Frutas:")
frutas = ["manzana", "banana", "naranja", "uva"]
for fruta in frutas:
    print(f"  - {fruta}")

print()

# ============================================================================
# PARTE 7: CONTROL DE FLUJO (break, continue)
# ============================================================================
print("PARTE 7: CONTROL DE FLUJO (break, continue)")
print("-" * 60)

# break - salir del bucle
print("Contar hasta encontrar 5 (break):")
for i in range(1, 11):
    if i == 5:
        print(f"  ¡Encontré {i}, saliendo del bucle!")
        break
    print(f"  Número: {i}")

print()

# continue - saltar iteración
print("Números impares del 1 al 10 (continue):")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Saltar números pares
    print(f"  {i}", end=" ")
print()
print()

# ============================================================================
# PARTE 8: ENTRADA Y SALIDA INTERACTIVA
# ============================================================================
print("PARTE 8: ENTRADA Y SALIDA INTERACTIVA")
print("-" * 60)

# Pedir datos al usuario
nombre_usuario = input("¿Cuál es tu nombre? ")
edad_usuario = int(input("¿Cuántos años tienes? "))
altura_usuario = float(input("¿Cuál es tu altura en metros? "))

# Procesar datos
categoria_edad = ""
if edad_usuario < 13:
    categoria_edad = "niño"
elif edad_usuario < 18:
    categoria_edad = "adolescente"
else:
    categoria_edad = "adulto"

# Mostrar resultados
print()
print("Datos capturados:")
print(f"  Nombre: {nombre_usuario}")
print(f"  Edad: {edad_usuario} años ({categoria_edad})")
print(f"  Altura: {altura_usuario} m")
print()

# ============================================================================
# PARTE 9: PROBLEMA INTEGRADO - CALCULADORA DE PROMEDIO
# ============================================================================
print("PARTE 9: PROBLEMA INTEGRADO - CALCULADORA DE PROMEDIO")
print("-" * 60)

cantidad_calificaciones = 0
suma_calificaciones = 0

# Pedir calificaciones
print("Ingresa calificaciones (de 0 a 100):")
while cantidad_calificaciones < 3:
    calificacion = float(input(f"  Calificación {cantidad_calificaciones + 1}: "))
    
    if 0 <= calificacion <= 100:
        suma_calificaciones = suma_calificaciones + calificacion
        cantidad_calificaciones = cantidad_calificaciones + 1
    else:
        print("  Error: La calificación debe estar entre 0 y 100")

# Calcular promedio
promedio = suma_calificaciones / cantidad_calificaciones

# Determinar letra
if promedio >= 90:
    letra = "A"
elif promedio >= 80:
    letra = "B"
elif promedio >= 70:
    letra = "C"
elif promedio >= 60:
    letra = "D"
else:
    letra = "F"

# Mostrar resultados
print()
print(f"Promedio: {promedio:.2f}")
print(f"Calificación en letra: {letra}")

if letra in ["A", "B", "C", "D"]:
    print("¡Aprobado!")
else:
    print("Reprobado - Necesitas estudiar más")

print()
print("=" * 60)
print("FIN DEL PROGRAMA DE REPASO")
print("=" * 60)

