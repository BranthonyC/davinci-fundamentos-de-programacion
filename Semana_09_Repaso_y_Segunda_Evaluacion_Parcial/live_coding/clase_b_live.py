# ================================================================
# SEMANA 09 - CLASE B: DETECCIÓN DE ERRORES (Debugging Intensivo)
# ================================================================
# Tema: Identificar y corregir 5 tipos de errores comunes
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Thonny
# 
# Estrategia: Mostramos un programa con error, se ejecuta, vemos
# el error, explicamos QUÉ está mal y POR QUÉ, luego lo arreglamos
# en vivo. Esto prepara a estudiantes para el examen.
# ================================================================

# === ERROR 1: SINTAXIS - CADENA SIN CERRAR ===
# Tipo: SyntaxError
# ¿Qué falta? Una comilla de cierre
# Severidad: El programa no corre en absoluto

# Código CON ERROR:
# nombre = "Juan
# print(nombre)

# ERROR: SyntaxError: unterminated string literal
# Explicación: Python no sabe dónde termina el string. 
# Las comillas deben venir en parejas: " ... "

# CÓDIGO CORREGIDO:
nombre = "Juan"
print(nombre)

# OUTPUT ESPERADO:
# Juan


# === ERROR 2: NOMBREVARIABLE INCORRECTO ===
# Tipo: NameError
# ¿Qué falta? Variable definida de forma diferente
# Severidad: El programa corre hasta esa línea, luego falla

# Código CON ERROR:
# edad = 25
# print(edád)  # ¡Acento! Python ve edád como otra variable

# ERROR: NameError: name 'edád' is not defined
# Explicación: Definimos 'edad' pero usamos 'edád'
# Python es case-sensitive y acentos-sensitive
# CONSEJO: Evita acentos en nombres de variables

# CÓDIGO CORREGIDO:
edad = 25
print(edad)

# OUTPUT ESPERADO:
# 25


# === ERROR 3: TIPO INCOMPATIBLE ===
# Tipo: TypeError
# ¿Qué falta? Conversión de tipos
# Severidad: El programa corre pero falla en la operación

# Código CON ERROR:
# numero = "10"
# resultado = numero + 5
# print(resultado)

# ERROR: TypeError: can only concatenate str (not "int") to str
# Explicación: 'numero' es string ("10"), no número (10)
# No puedes sumar string + int directamente
# Solución: Convierte con int()

# CÓDIGO CORREGIDO:
numero = "10"
resultado = int(numero) + 5
print(resultado)

# OUTPUT ESPERADO:
# 15


# === ERROR 4: INDENTACIÓN FALTANTE ===
# Tipo: IndentationError
# ¿Qué falta? Espacios al inicio de la línea
# Severidad: El programa no corre

# Código CON ERROR:
# for i in range(5):
# print(i)

# ERROR: IndentationError: expected an indented block
# Explicación: El código DENTRO del for debe estar indentado (movido a la derecha)
# Python usa indentación para saber qué código está "adentro" del bloque

# CÓDIGO CORREGIDO:
for i in range(5):
    print(i)

# OUTPUT ESPERADO:
# 0
# 1
# 2
# 3
# 4


# === ERROR 5: ASIGNACIÓN vs COMPARACIÓN ===
# Tipo: SyntaxError
# ¿Qué falta? Distinguir = de ==
# Severidad: Muy sutil. Es el error más frecuente en exámenes

# Código CON ERROR:
# numero = 10
# if numero = 10:  # ¡Asignación! Debería ser comparación
#     print("Es diez")

# ERROR: SyntaxError: invalid syntax
# Explicación:
# = es ASIGNACIÓN: numero = 10 (le damos un valor)
# == es COMPARACIÓN: numero == 10 (preguntamos si son iguales)
# En condicionales SIEMPRE usamos ==

# CÓDIGO CORREGIDO:
numero = 10
if numero == 10:
    print("Es diez")

# OUTPUT ESPERADO:
# Es diez


# ================================================================
# SESIÓN DE PRÁCTICA: CREA TU PROPIO ERROR
# ================================================================
# Ahora ustedes inventan un programa con un error.
# Lo ejecutan, capturan el error, y se lo muestran al profesor.
# El profesor lo corrige en vivo y explica qué aprendemos.

# Ejemplo que podrían crear:
# suma = 0
# for x in range(1 10):  # ERROR: Falta coma
#     suma += x
# print(suma)

