# ====================================================================
# CLASE EN VIVO - Semana 1, Clase B
# Tema: Variables Avanzadas y Tipos de Datos - Perfil del Programador
# Duración: 50 minutos de live coding
# Herramienta recomendada: Thonny (ver panel de variables)
# Python version: 3.7+
# ====================================================================

# CONTEXTO: Vamos a crear un sistema que guarde información de estudiantes
# usando todos los tipos de datos de Python
# Los estudiantes verán cómo Python maneja diferentes tipos simultáneamente


# === PASO 1: Repaso - Variables Básicas ===
# Duración: 5 minutos
# Objetivo: Recordar lo que aprendimos la clase pasada
# Concepto: Diferentes tipos para diferentes datos

print("=" * 60)
print("SISTEMA DE REGISTRO DE ESTUDIANTES")
print("=" * 60 + "\n")

# Datos de un estudiante (el profesor se toma a sí mismo como ejemplo)
nombre = "Carlos"
apellido = "García"
edad = 35  # ENTERO
altura_metros = 1.75  # DECIMAL
es_profesor = True  # BOOLEANO (verdadero/falso)

print("Estudiante Ejemplo (Profesor):")
print(f"  Nombre: {nombre} {apellido}")
print(f"  Edad: {edad} años")
print(f"  Altura: {altura_metros} metros")
print(f"  ¿Es profesor? {es_profesor}")

# EXPLICACIÓN:
# int = números enteros (edad, cantidad, etc.)
# float = números con decimales (altura, peso, calificaciones)
# str = texto (nombre, ciudad, etc.)
# bool = verdadero (True) o falso (False)

# SALIDA ESPERADA:
# Estudiante Ejemplo (Profesor):
#   Nombre: Carlos García
#   Edad: 35 años
#   Altura: 1.75 metros
#   ¿Es profesor? True


# === PASO 2: Crear un Estudiante Completo ===
# Duración: 10 minutos
# Objetivo: Pedir todos los datos de un estudiante real
# Concepto: input() + conversión de tipos

print("\n" + "=" * 60)
print("REGISTRO DE NUEVO ESTUDIANTE")
print("=" * 60 + "\n")

# Pedir datos al usuario
print("Por favor, completa tu información:")

# Texto simple (no necesita conversión)
est_nombre = input("\n¿Cuál es tu nombre? ")
est_apellido = input("¿Cuál es tu apellido? ")
est_ciudad = input("¿De qué ciudad eres? ")

# Números enteros (necesita int())
est_edad_texto = input("\n¿Cuántos años tienes? ")
est_edad = int(est_edad_texto)

# Números decimales (necesita float())
est_altura_texto = input("¿Cuál es tu altura en metros? (ejemplo: 1.75) ")
est_altura = float(est_altura_texto)

# Peso también es decimal
est_peso_texto = input("¿Cuál es tu peso en kg? (ejemplo: 65.5) ")
est_peso = float(est_peso_texto)

# Booleano: preguntar si tiene experiencia en programación
experiencia_texto = input("\n¿Tienes experiencia previa en programación? (si/no) ")
tiene_experiencia = experiencia_texto.lower() == "si"  # True si escribió "si"

# EXPLICACIÓN:
# .lower() convierte el texto a minúsculas
# == compara si son iguales (veremos esto más en la clase de condicionales)
# El resultado es True o False

# SALIDA ESPERADA (ejemplo):
# Por favor, completa tu información:
# 
# ¿Cuál es tu nombre? María
# ¿Cuál es tu apellido? López
# ¿De qué ciudad eres? Madrid
# 
# ¿Cuántos años tienes? 19
# ¿Cuál es tu altura en metros? (ejemplo: 1.75) 1.68
# ¿Cuál es tu peso en kg? (ejemplo: 65.5) 62.3
# 
# ¿Tienes experiencia previa en programación? (si/no) no


# === PASO 3: Mostrar el Registro Completo ===
# Duración: 8 minutos
# Objetivo: Mostrar la información capturada de forma organizada
# Concepto: Formateo de salida con f-strings

print("\n" + "=" * 60)
print("REGISTRO COMPLETADO")
print("=" * 60)

print(f"\nNombre Completo: {est_nombre} {est_apellido}")
print(f"Edad: {est_edad} años")
print(f"Ciudad: {est_ciudad}")
print(f"\nData Física:")
print(f"  Altura: {est_altura} metros")
print(f"  Peso: {est_peso} kg")
print(f"\nExperiencia Previa: {'Sí' if tiene_experiencia else 'No'}")

# EXPLICACIÓN:
# La línea con 'if' es una forma compacta de escribir condicionales
# 'Sí' if tiene_experiencia else 'No' significa:
#   SI tiene_experiencia es True, muestra 'Sí'
#   SI no, muestra 'No'

# SALIDA ESPERADA (ejemplo):
# Nombre Completo: María López
# Edad: 19 años
# Ciudad: Madrid
# 
# Data Física:
#   Altura: 1.68 metros
#   Peso: 62.3 kg
# 
# Experiencia Previa: No


# === PASO 4: Calcular el IMC (Índice de Masa Corporal) ===
# Duración: 8 minutos
# Objetivo: Usar variables en operaciones matemáticas
# Concepto: IMC = peso / (altura ^ 2)

# Fórmula: IMC = peso en kg / (altura en metros) ^ 2

imc = est_peso / (est_altura ** 2)

# Redondear a 2 decimales
imc_redondeado = round(imc, 2)

print(f"\n" + "=" * 60)
print("CÁLCULOS DE SALUD")
print("=" * 60)
print(f"\nIMC (Índice de Masa Corporal):")
print(f"  Fórmula: peso / (altura ^ 2)")
print(f"  IMC: {imc_redondeado}")

# Determinar categoría de IMC (esto es para mostrar, veremos condicionales después)
if imc_redondeado < 18.5:
    categoria_imc = "Bajo peso"
elif imc_redondeado < 25:
    categoria_imc = "Peso normal"
elif imc_redondeado < 30:
    categoria_imc = "Sobrepeso"
else:
    categoria_imc = "Obesidad"

print(f"  Categoría: {categoria_imc}")

# EXPLICACIÓN:
# ** es la potencia (altura ** 2 = altura al cuadrado)
# round(número, decimales) redondea a N decimales
# if/elif/else veremos en detalle pronto
# Por ahora mostramos que Python entiende lógica

# SALIDA ESPERADA (ejemplo):
# 
# ==============================================================
# CÁLCULOS DE SALUD
# ==============================================================
# 
# IMC (Índice de Masa Corporal):
#   Fórmula: peso / (altura ^ 2)
#   IMC: 22.03
#   Categoría: Peso normal


# === PASO 5: Mostrar Todos los Tipos de Datos ===
# Duración: 8 minutos
# Objetivo: Ver claramente qué tipo es cada variable
# Concepto: type() y cómo Python sabe qué hacer con cada uno

print(f"\n" + "=" * 60)
print("ANÁLISIS DE TIPOS DE DATOS")
print("=" * 60 + "\n")

print("Variable | Valor | Tipo Python")
print("-" * 60)

# Mostrar tipo de cada variable
print(f"est_nombre | {est_nombre} | {type(est_nombre).__name__}")
print(f"est_edad | {est_edad} | {type(est_edad).__name__}")
print(f"est_altura | {est_altura} | {type(est_altura).__name__}")
print(f"est_peso | {est_peso} | {type(est_peso).__name__}")
print(f"tiene_experiencia | {tiene_experiencia} | {type(tiene_experiencia).__name__}")
print(f"imc_redondeado | {imc_redondeado} | {type(imc_redondeado).__name__}")

# EXPLICACIÓN:
# type(variable).__name__ nos da el nombre del tipo como texto
# <class 'str'> -> 'str'
# <class 'int'> -> 'int'
# <class 'float'> -> 'float'
# <class 'bool'> -> 'bool'

# SALIDA ESPERADA (ejemplo):
# Variable | Valor | Tipo Python
# ____________________________________________________________
# est_nombre | María | str
# est_edad | 19 | int
# est_altura | 1.68 | float
# est_peso | 62.3 | float
# tiene_experiencia | False | bool
# imc_redondeado | 22.03 | float


# === PASO 6: Operaciones Especiales por Tipo ===
# Duración: 8 minutos
# Objetivo: Ver cómo cada tipo tiene operaciones diferentes
# Concepto: Polimorfismo (comportamiento diferente según tipo)

print(f"\n" + "=" * 60)
print("OPERACIONES CON DIFERENTES TIPOS")
print("=" * 60 + "\n")

# STRINGS: Se pueden concatenar y repetir
print("Operaciones con STRINGS:")
nombre_completo = est_nombre + " " + est_apellido
print(f"  Concatenación: {est_nombre} + {est_apellido} = {nombre_completo}")

nombre_repetido = est_nombre * 3
print(f"  Repetición: {est_nombre} * 3 = {nombre_repetido}")

# INTEGERS Y FLOATS: Operaciones matemáticas
print("\nOperaciones con NÚMEROS:")
edad_en_5_anos = est_edad + 5
print(f"  Suma: {est_edad} + 5 = {edad_en_5_anos} años")

peso_doble = est_peso * 2
print(f"  Multiplicación: {est_peso} * 2 = {peso_doble} kg")

altura_en_cm = est_altura * 100
print(f"  Multiplicación: {est_altura} * 100 = {altura_en_cm} cm")

# BOOLEANS: Operaciones lógicas (veremos más después)
print("\nOperaciones con BOOLEANOS:")
print(f"  tiene_experiencia: {tiene_experiencia}")
print(f"  not tiene_experiencia: {not tiene_experiencia}")
print(f"  tiene_experiencia and False: {tiene_experiencia and False}")
print(f"  tiene_experiencia or False: {tiene_experiencia or False}")

# EXPLICACIÓN:
# + para strings = concatenación (unir)
# * para strings = repetición (repetir)
# + - * / para números = matemáticas
# not, and, or para booleanos = lógica (veremos más)

# SALIDA ESPERADA (ejemplo):
# Operaciones con STRINGS:
#   Concatenación: María + López = María López
#   Repetición: María * 3 = MaríaMaríaMaría
# 
# Operaciones con NÚMEROS:
#   Suma: 19 + 5 = 24 años
#   Multiplicación: 62.3 * 2 = 124.6 kg
#   Multiplicación: 1.68 * 100 = 168.0 cm
# 
# Operaciones con BOOLEANOS:
#   tiene_experiencia: False
#   not tiene_experiencia: True
#   tiene_experiencia and False: False
#   tiene_experiencia or False: False


# === PASO 7: Guardar Todo en una Estructura (Diccionario) ===
# Duración: 8 minutos
# Objetivo: Introducir una forma más organizada de guardar datos
# Concepto: Diccionario (dictionary) - colección de pares clave-valor

print(f"\n" + "=" * 60)
print("GUARDANDO EN UNA ESTRUCTURA (DICCIONARIO)")
print("=" * 60 + "\n")

# Un diccionario guarda datos organizados con etiquetas
estudiante = {
    "nombre": est_nombre,
    "apellido": est_apellido,
    "edad": est_edad,
    "ciudad": est_ciudad,
    "altura": est_altura,
    "peso": est_peso,
    "experiencia": tiene_experiencia,
    "imc": imc_redondeado
}

# Acceder a valores en el diccionario
print("Datos almacenados en estructura:")
print(f"  Nombre: {estudiante['nombre']}")
print(f"  Edad: {estudiante['edad']}")
print(f"  IMC: {estudiante['imc']}")

# Iterar sobre todos los pares clave-valor
print("\nTodos los datos:")
for clave, valor in estudiante.items():
    print(f"  {clave}: {valor}")

# EXPLICACIÓN:
# Diccionario = { "clave": valor, "otra_clave": otro_valor }
# Acceder: diccionario['clave']
# Esto es más organizado que tener muchas variables sueltas
# Veremos más de esto en próximas clases

# SALIDA ESPERADA (ejemplo):
# Datos almacenados en estructura:
#   Nombre: María
#   Edad: 19
#   IMC: 22.03
# 
# Todos los datos:
#   nombre: María
#   apellido: López
#   edad: 19
#   ciudad: Madrid
#   altura: 1.68
#   peso: 62.3
#   experiencia: False
#   imc: 22.03


# === RESUMEN FINAL ===
# Duración: 5 minutos
# Objetivo: Consolidar lo aprendido

print(f"\n" + "=" * 60)
print("RESUMEN DE TIPOS DE DATOS")
print("=" * 60 + "\n")

print("Tipo | Ejemplo | Uso")
print("-" * 60)
print("str | 'María' | Guardar texto (nombres, ciudades, etc.)")
print("int | 19 | Guardar números enteros (edad, cantidad)")
print("float | 1.68 | Guardar números decimales (altura, peso)")
print("bool | True/False | Guardar sí/no (experiencia sí/no)")
print("dict | {'name': 'María'} | Guardar datos organizados")

print("\n" + "=" * 60)
print("PRÓXIMA CLASE: Aprenderemos a TOMAR DECISIONES")
print("¿Y si la edad > 18? ¿Y si el IMC < 25? ¿Y si...?")
print("=" * 60)

