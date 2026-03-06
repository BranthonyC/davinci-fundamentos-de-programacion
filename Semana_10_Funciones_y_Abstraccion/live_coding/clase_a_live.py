# ================================================================
# SEMANA 10 - CLASE A: DEL CÓDIGO REPETIDO A LA FUNCIÓN
# ================================================================
# Tema: Refactorización en vivo - extraer funciones
# Duración: 50 minutos de live coding
# Herramienta recomendada: Python Tutor o VSCode
# 
# Objetivo pedagógico: Mostrar cómo identificar código duplicado
# y transformarlo en una función reutilizable.
# ================================================================

# === PASO 1: EL PROBLEMA - CÓDIGO CON REPETICIÓN ===
# Escribe esto lentamente, línea por línea, mientras explicas

# Necesitamos convertir temperaturas de Celsius a Fahrenheit
# Pero de una forma MUY mala (repetida):

celsius1 = 0
fahrenheit1 = (celsius1 * 9/5) + 32
print(f"{celsius1}°C = {fahrenheit1}°F")

celsius2 = 100
fahrenheit2 = (celsius2 * 9/5) + 32
print(f"{celsius2}°C = {fahrenheit2}°F")

celsius3 = 37
fahrenheit3 = (celsius3 * 9/5) + 32
print(f"{celsius3}°C = {fahrenheit3}°F")

# OUTPUT:
# 0°C = 32.0°F
# 100°C = 212.0°F
# 37°C = 98.6°F

# PREGUNTA: ¿Ven el patrón? ¿Qué se repite?
# RESPUESTA: La fórmula (celsius * 9/5) + 32 aparece 3 veces
# PROBLEMA: Si quiero convertir 100 temperaturas, escribo 300 líneas


# === PASO 2: IDENTIFICA EL PATRÓN ===
# La fórmula que se repite es:
# fahrenheit = (celsius * 9/5) + 32
# 
# El patrón es: recibo un número, aplico una transformación, devuelvo el resultado


# === PASO 3: CREA LA FUNCIÓN ===
# Ahora vamos a "empaquetar" ese patrón en una función
# Nombre descriptivo: celsius_a_fahrenheit
# Parámetro: celsius (qué recibe)
# Return: el resultado

def celsius_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit


# === PASO 4: USA LA FUNCIÓN ===
# En lugar de escribir la fórmula 3 veces, la llamamos 3 veces

resultado1 = celsius_a_fahrenheit(0)
print(f"0°C = {resultado1}°F")

resultado2 = celsius_a_fahrenheit(100)
print(f"100°C = {resultado2}°F")

resultado3 = celsius_a_fahrenheit(37)
print(f"37°C = {resultado3}°F")

# OUTPUT:
# 0°C = 32.0°F
# 100°C = 212.0°F
# 37°C = 98.6°F


# === PASO 5: REFACTORIZA AÚN MÁS ===
# Ahora noto que el print también es repetido:
# print(f"...°C = {...}°F")
# 
# Voy a crear OTRA función para esto

def celsius_a_fahrenheit_optimizado(celsius):
    return (celsius * 9/5) + 32

def mostrar_temperatura(celsius):
    fahrenheit = celsius_a_fahrenheit_optimizado(celsius)
    print(f"{celsius}°C = {fahrenheit}°F")


# === PASO 6: USA AMBAS FUNCIONES ===
# Ahora cada conversión es una línea

mostrar_temperatura(0)
mostrar_temperatura(100)
mostrar_temperatura(37)

# OUTPUT:
# 0°C = 32.0°F
# 100°C = 212.0°F
# 37°C = 98.6°F


# === PASO 7: COMPARACIÓN VISUAL ===
print("\n=== COMPARACIÓN ===")
print("VERSIÓN 1 (Con repetición): 10 líneas de código")
print("VERSIÓN 2 (Con funciones): 3 líneas de llamadas + 6 líneas de definición")
print("Beneficio: Si hay un error en la fórmula, solo lo arreglamos EN UN LUGAR")

