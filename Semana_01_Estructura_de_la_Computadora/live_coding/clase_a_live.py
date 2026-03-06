# ====================================================================
# CLASE EN VIVO - Semana 1, Clase A
# Tema: Nuestro Primer Programa en Python - Estructura de la Computadora
# Duración: 50 minutos de live coding
# Herramienta recomendada: Thonny (ver variables en tiempo real)
# URL: https://thonny.org/
# ====================================================================

# El profesor escribirá LENTAMENTE cada sección
# Explicará CADA línea mientras la escribe
# Los estudiantes copiarán en sus propias máquinas


# === PASO 1: El Clásico "Hola Mundo" ===
# Duración: 5 minutos
# Objetivo: Ejecutar el programa más simple posible
# Concepto: print() es una función que muestra texto en pantalla

# (El profesor escribe aquí EN VIVO)
print("Hola Mundo")

# EXPLICACIÓN: print() es una función. Las funciones hacen cosas.
# print() específicamente muestra texto en la pantalla.
# El texto va dentro de las comillas y paréntesis.

# SALIDA ESPERADA:
# Hola Mundo


# === PASO 2: Print con Múltiples Líneas ===
# Duración: 5 minutos
# Objetivo: Mostrar que podemos print múltiples veces
# Concepto: Cada print() nueva línea va en una línea diferente

print("Bienvenido a Python")
print("Mi nombre es el Profesor")
print("Hoy vamos a aprender a programar")

# EXPLICACIÓN: Cada print() es una nueva línea en la salida.
# Python lee el código de arriba a abajo, línea por línea.
# Esto se llama EJECUCIÓN SECUENCIAL.

# SALIDA ESPERADA:
# Bienvenido a Python
# Mi nombre es el Profesor
# Hoy vamos a aprender a programar


# === PASO 3: Introducción a Variables ===
# Duración: 8 minutos
# Objetivo: Entender qué es una variable
# Concepto: Una variable es un "contenedor" que guarda información

# (El profesor explica mientras escribe)
# "Vamos a crear variables que guarden información sobre la computadora"

nombre_computadora = "Mi Laptop Gamer"
procesador = "Intel Core i7"
ram_gb = 16
disco_tb = 1

# EXPLICACIÓN:
# nombre_computadora = guarda texto (string)
# procesador = guarda texto (string)
# ram_gb = guarda número (integer)
# disco_tb = guarda número decimal (float)
# 
# El símbolo "=" significa "asigna el valor a la derecha a la variable de la izquierda"
# NO significa "es igual a" matemáticamente, sino "guarda esto en esta caja"

# Ahora imprimimos las variables
print(nombre_computadora)
print(procesador)
print(ram_gb)
print(disco_tb)

# SALIDA ESPERADA:
# Mi Laptop Gamer
# Intel Core i7
# 16
# 1


# === PASO 4: Combinando Print con Texto y Variables ===
# Duración: 8 minutos
# Objetivo: Mostrar cómo mezclar texto y variables
# Concepto: F-strings (formatted strings)

# Forma antigua (no la usamos, pero mencionamos):
# print("La computadora es " + nombre_computadora)  # Concatenación

# Forma moderna (la que usamos):
print(f"La computadora es: {nombre_computadora}")
print(f"Procesador: {procesador}")
print(f"RAM: {ram_gb} GB")
print(f"Disco: {disco_tb} TB")

# EXPLICACIÓN:
# Las f-strings (strings con "f" al inicio) permiten poner variables dentro { }
# {nombre_computadora} es reemplazado por el valor: "Mi Laptop Gamer"
# Esto hace el código mucho más legible

# SALIDA ESPERADA:
# La computadora es: Mi Laptop Gamer
# Procesador: Intel Core i7
# RAM: 16 GB
# Disco: 1 TB


# === PASO 5: Función type() - Ver el tipo de datos ===
# Duración: 7 minutos
# Objetivo: Entender qué tipo de dato es cada variable
# Concepto: Todo en Python tiene un TIPO (string, int, float, bool)

print("\nVamos a ver el TIPO de cada variable:")
print(f"Tipo de 'nombre_computadora': {type(nombre_computadora)}")
print(f"Tipo de 'ram_gb': {type(ram_gb)}")
print(f"Tipo de 'disco_tb': {type(disco_tb)}")

# EXPLICACIÓN:
# type() es una función que nos dice qué tipo es algo
# <class 'str'> = STRING = texto
# <class 'int'> = INTEGER = número entero
# <class 'float'> = FLOAT = número decimal
# 
# ¿Por qué importa? Porque algunas operaciones solo funcionan con ciertos tipos

# SALIDA ESPERADA:
# Vamos a ver el TIPO de cada variable:
# Tipo de 'nombre_computadora': <class 'str'>
# Tipo de 'ram_gb': <class 'int'>
# Tipo de 'disco_tb': <class 'float'>


# === PASO 6: Operaciones Matemáticas ===
# Duración: 8 minutos
# Objetivo: Mostrar que podemos hacer matemáticas con variables
# Concepto: Python puede sumar, restar, multiplicar, dividir

# Tengo 16 GB de RAM, pero 2 GB los usa el Sistema Operativo
ram_disponible = ram_gb - 2
print(f"RAM disponible para programas: {ram_disponible} GB")

# Cada GB tiene 1024 MB
ram_disponible_mb = ram_disponible * 1024
print(f"RAM disponible en MB: {ram_disponible_mb} MB")

# Si tengo 1 TB en disco, ¿cuántos GB son?
disco_gb = disco_tb * 1024
print(f"Disco en GB: {disco_gb} GB")

# Si divido el disco entre 3 usuarios, ¿cuánto le toca a cada uno?
disco_por_usuario = disco_gb / 3
print(f"Disco por usuario: {disco_por_usuario} GB")

# EXPLICACIÓN:
# - = resta
# * = multiplicación
# / = división (resultado es float)
# // = división entera (resultado es int)
# % = módulo (resto de la división)
# ** = potencia

# SALIDA ESPERADA:
# RAM disponible para programas: 14 GB
# RAM disponible en MB: 14336 MB
# Disco en GB: 1024 GB
# Disco por usuario: 341.3333333333333 GB


# === PASO 7: Input - Pedirle datos al usuario ===
# Duración: 10 minutos
# Objetivo: El programa interactúa con el usuario
# Concepto: input() detiene el programa y espera que el usuario escriba algo

print("\n" + "=" * 50)
print("AHORA QUEREMOS TU COMPUTADORA")
print("=" * 50 + "\n")

# input() espera que el usuario escriba algo y presione ENTER
tu_nombre = input("¿Cuál es tu nombre? ")
print(f"Hola {tu_nombre}, bienvenido a la clase")

# Pedimos datos de su computadora
su_procesador = input("¿Qué procesador tienes? ")
su_ram_texto = input("¿Cuánta RAM tienes (en GB)? ")

# IMPORTANTE: input() siempre retorna un STRING (texto)
# Si queremos usarlo como número, debemos convertir con int() o float()
su_ram = int(su_ram_texto)  # Convertir de texto a número

print(f"\nResumen de {tu_nombre}:")
print(f"  Procesador: {su_procesador}")
print(f"  RAM: {su_ram} GB")

# Ahora podemos hacer operaciones matemáticas
su_ram_disponible = su_ram - 2
print(f"  RAM disponible: {su_ram_disponible} GB")

# EXPLICACIÓN:
# input() siempre retorna STRING, aunque escribas números
# si escribes "16", input() retorna el STRING "16", no el número 16
# int("16") convierte el STRING "16" al NÚMERO 16
# Luego podemos hacer operaciones matemáticas

# SALIDA ESPERADA (ejemplo):
# ¿Cuál es tu nombre? Juan
# Hola Juan, bienvenido a la clase
# ¿Qué procesador tienes? AMD Ryzen 5
# ¿Cuánta RAM tienes (en GB)? 8
# 
# Resumen de Juan:
#   Procesador: AMD Ryzen 5
#   RAM: 8 GB
#   RAM disponible: 6 GB


# === PASO 8: Crear un "Perfil" Completo (Desafío Final) ===
# Duración: 10 minutos
# Objetivo: Combinar todo lo aprendido
# Concepto: Organizar información en un formato bonito

print("\n" + "=" * 60)
print("PERFIL COMPLETO DE LA COMPUTADORA")
print("=" * 60 + "\n")

# Pedimos todos los datos
nombre = input("Nombre del propietario: ")
procesador_pc = input("Procesador: ")
ram_pc_texto = input("RAM (GB): ")
disco_pc_texto = input("Disco (GB): ")
sistema_operativo = input("Sistema Operativo (Windows/Mac/Linux): ")

# Convertir a números
ram_pc = int(ram_pc_texto)
disco_pc = int(disco_pc_texto)

# Calcular algunos datos útiles
ram_disponible_pc = ram_pc - 2
disco_disponible_pc = disco_pc - 50  # Asumimos 50 GB para el SO

# Mostrar el perfil de forma bonita
print("\n" + "=" * 60)
print("PERFIL GUARDADO")
print("=" * 60)
print(f"\nPropietario: {nombre}")
print(f"\nEspecificaciones Técnicas:")
print(f"  - Procesador: {procesador_pc}")
print(f"  - RAM Total: {ram_pc} GB")
print(f"  - RAM Disponible: {ram_disponible_pc} GB")
print(f"  - Disco Total: {disco_pc} GB")
print(f"  - Disco Disponible: {disco_disponible_pc} GB")
print(f"  - Sistema Operativo: {sistema_operativo}")

print("\n" + "=" * 60)

# EXPLICACIÓN FINAL:
# Hemos aprendido:
# 1. print() - mostrar información
# 2. Variables - guardar datos
# 3. Tipos de datos - str, int, float
# 4. Operaciones matemáticas - +, -, *, /
# 5. input() - pedir datos al usuario
# 6. Conversión de tipos - int(), float(), str()
# 7. F-strings - mezclar texto y variables
# 8. Organización - estructura clara de código

# PRÓXIMA CLASE: Vamos a aprender a TOMAR DECISIONES con if/else
# Podremos decir: "SI tienes mucha RAM, ENTONCES tu PC es potente"

