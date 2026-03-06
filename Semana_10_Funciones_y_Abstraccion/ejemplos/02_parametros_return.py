#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Parámetros y Valores de Retorno - Semana 10

Demuestra:
- Parámetros múltiples
- Múltiples retornos
- Parámetros por defecto
- Valores de retorno complejos
"""

print("=" * 70)
print("PARÁMETROS Y VALORES DE RETORNO AVANZADOS")
print("=" * 70)
print()

# ============================================================================
# EJEMPLO 1: Múltiples parámetros
# ============================================================================
print("1. Múltiples parámetros")
print("-" * 70)

def presentarse(nombre, edad, profesion):
    """Presenta a una persona con múltiples datos"""
    mensaje = f"{nombre} tiene {edad} años y es {profesion}"
    return mensaje

print(presentarse("Juan", 30, "ingeniero"))
print(presentarse("María", 28, "doctora"))
print()

# ============================================================================
# EJEMPLO 2: Parámetros por defecto
# ============================================================================
print("2. Parámetros por defecto")
print("-" * 70)

def crear_email(usuario, dominio="example.com"):
    """Crea un email con dominio opcional"""
    return f"{usuario}@{dominio}"

print(crear_email("juan"))                      # juan@example.com
print(crear_email("maria", "gmail.com"))        # maria@gmail.com
print(crear_email("carlos", "empresa.com"))     # carlos@empresa.com
print()

# ============================================================================
# EJEMPLO 3: Múltiples retornos
# ============================================================================
print("3. Múltiples retornos (tuplas)")
print("-" * 70)

def obtener_datos_estudiante():
    """Devuelve múltiples datos del estudiante"""
    nombre = "Juan"
    edad = 20
    promedio = 85.5
    return nombre, edad, promedio

# Desempacar los retornos
nombre, edad, promedio = obtener_datos_estudiante()
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"Promedio: {promedio}")
print()

# ============================================================================
# EJEMPLO 4: Retornar diccionario
# ============================================================================
print("4. Retornar diccionario")
print("-" * 70)

def obtener_perfil(nombre):
    """Retorna un perfil como diccionario"""
    if nombre == "Juan":
        return {
            "nombre": "Juan",
            "edad": 25,
            "ciudad": "Madrid",
            "profesion": "Ingeniero"
        }
    return None

perfil = obtener_perfil("Juan")
print(f"Nombre: {perfil['nombre']}")
print(f"Edad: {perfil['edad']}")
print(f"Ciudad: {perfil['ciudad']}")
print()

# ============================================================================
# EJEMPLO 5: Funciones que validan y retornan dos valores
# ============================================================================
print("5. Validación con múltiples retornos")
print("-" * 70)

def validar_edad(edad):
    """
    Valida una edad.
    Retorna: (es_valida, mensaje)
    """
    if edad < 0 or edad > 150:
        return False, "Edad fuera de rango"
    elif edad < 18:
        return True, "Es menor de edad"
    else:
        return True, "Es mayor de edad"

# Probar la función
edades = [25, -5, 150, 17]
for edad in edades:
    valida, mensaje = validar_edad(edad)
    print(f"Edad {edad}: {mensaje}")
print()

# ============================================================================
# EJEMPLO 6: Parámetros nombrados (keyword arguments)
# ============================================================================
print("6. Argumentos nombrados")
print("-" * 70)

def presentar_libro(titulo, autor, año, paginas=100):
    """Presenta un libro con información"""
    return f"{titulo} de {autor} ({año}) - {paginas} páginas"

# Llamada con argumentos posicionales
print(presentar_libro("1984", "George Orwell", 1949, 328))

# Llamada con argumentos nombrados
print(presentar_libro(
    titulo="El Quijote",
    autor="Cervantes",
    año=1605,
    paginas=863
))

# Mezcla de posicionales y nombrados
print(presentar_libro("Python", "Guido", 1991, paginas=400))
print()

# ============================================================================
# EJEMPLO 7: Retornar valores booleanos
# ============================================================================
print("7. Funciones que retornan booleanos")
print("-" * 70)

def es_par(numero):
    """Retorna True si el número es par"""
    return numero % 2 == 0

def es_positivo(numero):
    """Retorna True si el número es positivo"""
    return numero > 0

numeros = [2, 5, -3, 8, 0, 11]
for num in numeros:
    par = "par" if es_par(num) else "impar"
    signo = "positivo" if es_positivo(num) else "negativo/cero"
    print(f"{num}: {par}, {signo}")
print()

# ============================================================================
# EJEMPLO 8: Función que retorna una función
# ============================================================================
print("8. Función que retorna otra función")
print("-" * 70)

def crear_multiplicador(factor):
    """Crea una función que multiplica por un factor"""
    def multiplicar(numero):
        return numero * factor
    return multiplicar

# Crear funciones específicas
duplicar = crear_multiplicador(2)
triplicar = crear_multiplicador(3)

print(f"Duplicar 5: {duplicar(5)}")
print(f"Triplicar 5: {triplicar(5)}")
print()

# ============================================================================
# EJEMPLO 9: Programa de calculadora con funciones
# ============================================================================
print("9. Mini calculadora")
print("-" * 70)

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b

def operacion(num1, num2, operador):
    """Realiza una operación según el operador"""
    if operador == "+":
        return sumar(num1, num2)
    elif operador == "-":
        return restar(num1, num2)
    elif operador == "*":
        return multiplicar(num1, num2)
    elif operador == "/":
        return dividir(num1, num2)
    else:
        return None

# Probar
num1 = float(input("Número 1: "))
num2 = float(input("Número 2: "))
op = input("Operador (+, -, *, /): ")

resultado = operacion(num1, num2, op)
if resultado is not None:
    print(f"Resultado: {resultado}")
else:
    print("Operación inválida")

print()
print("=" * 70)
print("FIN - Parámetros y retornos avanzados")
print("=" * 70)

