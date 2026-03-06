#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mini Retos para Práctica - Semana 09
Colección de pequeños desafíos para prepararse para el examen.

Cada reto presenta un problema simple que requiere aplicar
los conceptos aprendidos en las semanas 1-8.
"""

print("=" * 70)
print("MINI RETOS PARA PRÁCTICA - SEMANA 09")
print("=" * 70)
print()

# ============================================================================
# RETO 1: Verificar si es número par
# ============================================================================
print("RETO 1: Verificar si es número par")
print("-" * 70)

numero = int(input("Ingresa un número: "))

if numero % 2 == 0:
    print(f"{numero} es PAR")
else:
    print(f"{numero} es IMPAR")

print()

# ============================================================================
# RETO 2: Mayor de tres números
# ============================================================================
print("RETO 2: Encontrar el mayor de tres números")
print("-" * 70)

n1 = int(input("Número 1: "))
n2 = int(input("Número 2: "))
n3 = int(input("Número 3: "))

mayor = n1
if n2 > mayor:
    mayor = n2
if n3 > mayor:
    mayor = n3

print(f"El mayor es: {mayor}")
print()

# ============================================================================
# RETO 3: Contar números pares en rango
# ============================================================================
print("RETO 3: Contar números pares entre 1 y 50")
print("-" * 70)

pares = 0
for numero in range(2, 51, 2):  # Comienza en 2, incrementa de 2 en 2
    pares = pares + 1

print(f"Cantidad de números pares del 1 al 50: {pares}")

# Alternativa con contador manual
pares_alt = 0
for numero in range(1, 51):
    if numero % 2 == 0:
        pares_alt = pares_alt + 1

print(f"Verificación: {pares_alt}")
print()

# ============================================================================
# RETO 4: Suma de números hasta que ingrese 0
# ============================================================================
print("RETO 4: Suma de números (ingresa 0 para terminar)")
print("-" * 70)

suma = 0
contador = 0

while True:
    numero = int(input("Ingresa un número (0 para terminar): "))
    
    if numero == 0:
        break
    
    suma = suma + numero
    contador = contador + 1

if contador > 0:
    promedio = suma / contador
    print(f"Suma total: {suma}")
    print(f"Cantidad de números: {contador}")
    print(f"Promedio: {promedio:.2f}")
else:
    print("No ingresaste ningún número")

print()

# ============================================================================
# RETO 5: Tabla de multiplicar con validación
# ============================================================================
print("RETO 5: Tabla de multiplicar (validada)")
print("-" * 70)

numero_valido = False
while not numero_valido:
    numero = int(input("Ingresa un número (1-10): "))
    if 1 <= numero <= 10:
        numero_valido = True
    else:
        print("Debe estar entre 1 y 10")

print(f"\nTabla del {numero}:")
for i in range(1, 11):
    print(f"  {numero} x {i} = {numero * i}")

print()

# ============================================================================
# RETO 6: Adivinanza de número
# ============================================================================
print("RETO 6: Adivina el número secreto")
print("-" * 70)

numero_secreto = 42
adivinado = False
intentos = 0
max_intentos = 7

print("He pensado en un número entre 1 y 100")
print(f"Tienes {max_intentos} intentos para adivinarlo\n")

while not adivinado and intentos < max_intentos:
    intento = int(input(f"Intento {intentos + 1}: "))
    intentos = intentos + 1
    
    if intento == numero_secreto:
        print(f"¡GANASTE! El número era {numero_secreto}")
        print(f"Lo adivinaste en {intentos} intento(s)")
        adivinado = True
    elif intento < numero_secreto:
        print("El número es MAYOR")
    else:
        print("El número es MENOR")

if not adivinado:
    print(f"\nPerdiste. El número era {numero_secreto}")

print()

# ============================================================================
# RETO 7: Validación de edad y contraseña
# ============================================================================
print("RETO 7: Sistema de validación")
print("-" * 70)

# Validar edad
edad_valida = False
while not edad_valida:
    edad = int(input("¿Cuántos años tienes? "))
    if 0 <= edad <= 120:
        edad_valida = True
    else:
        print("Edad inválida")

# Validar contraseña
contrasena_valida = False
while not contrasena_valida:
    contrasena = input("Ingresa una contraseña (mín 5 caracteres): ")
    if len(contrasena) >= 5:
        contrasena_valida = True
    else:
        print("La contraseña es muy corta")

# Verificar acceso
if edad >= 18:
    print(f"\nAcceso concedido. Bienvenido (tienes {edad} años)")
else:
    print(f"\nAcceso denegado. Debes ser mayor de 18 años (tienes {edad})")

print()

# ============================================================================
# RETO 8: Patrón de pirámide
# ============================================================================
print("RETO 8: Crear una pirámide con asteriscos")
print("-" * 70)

altura = int(input("¿Cuál es la altura de la pirámide? "))

for fila in range(1, altura + 1):
    # Imprimir espacios
    for espacio in range(altura - fila):
        print(" ", end="")
    
    # Imprimir asteriscos
    for asterisco in range(fila):
        print("*", end="")
    
    print()  # Nueva línea

print()

# ============================================================================
# RETO 9: Números primos
# ============================================================================
print("RETO 9: Encontrar números primos")
print("-" * 70)

n = int(input("Hasta qué número buscar primos: "))

primos = []

for numero in range(2, n + 1):
    es_primo = True
    
    for divisor in range(2, numero):
        if numero % divisor == 0:
            es_primo = False
            break
    
    if es_primo:
        primos.append(numero)

print(f"Primos del 1 al {n}: {primos}")
print(f"Total encontrados: {len(primos)}")

print()

# ============================================================================
# RETO 10: Convertidor de temperatura
# ============================================================================
print("RETO 10: Convertidor de temperatura")
print("-" * 70)

print("1. Celsius a Fahrenheit")
print("2. Fahrenheit a Celsius")

opcion = int(input("Elige opción (1 o 2): "))

if opcion == 1:
    celsius = float(input("Temperatura en Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C = {fahrenheit:.2f}°F")
elif opcion == 2:
    fahrenheit = float(input("Temperatura en Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit}°F = {celsius:.2f}°C")
else:
    print("Opción inválida")

print()
print("=" * 70)
print("FIN DE LOS MINI RETOS")
print("=" * 70)

