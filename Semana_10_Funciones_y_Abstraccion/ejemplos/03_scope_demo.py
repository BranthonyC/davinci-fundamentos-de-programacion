#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demostración de Scope (Alcance) - Semana 10

Demuestra:
- Variables locales
- Variables globales
- Regla LEGB
- Buenas prácticas
"""

print("=" * 70)
print("DEMOSTRACIÓN DE SCOPE (ALCANCE)")
print("=" * 70)
print()

# ============================================================================
# EJEMPLO 1: Variables locales
# ============================================================================
print("1. Variables Locales")
print("-" * 70)

def crear_nombre():
    """Función con variable local"""
    nombre = "Carlos"  # Variable LOCAL
    print(f"Dentro de la función: {nombre}")
    return nombre

resultado = crear_nombre()
print(f"Resultado recibido: {resultado}")

# Esta línea causaría error:
# print(nombre)  # Error: nombre no está definido

print()

# ============================================================================
# EJEMPLO 2: Variables globales (acceso)
# ============================================================================
print("2. Variables Globales - Acceso")
print("-" * 70)

contador = 0  # Variable GLOBAL

def leer_contador():
    """Función que lee variable global"""
    print(f"El contador es: {contador}")

leer_contador()  # Puede acceder a contador
print()

# ============================================================================
# EJEMPLO 3: Variables globales (modificación)
# ============================================================================
print("3. Variables Globales - Modificación")
print("-" * 70)

contador = 0

def incrementar_con_global():
    """Usa global para modificar variable global"""
    global contador  # Declarar que vamos a modificar la global
    contador = contador + 1

print(f"Antes: {contador}")
incrementar_con_global()
print(f"Después: {contador}")
incrementar_con_global()
print(f"Después 2: {contador}")
print()

# ============================================================================
# EJEMPLO 4: Sin global (no modifica la global)
# ============================================================================
print("4. Sin 'global' - Crea variable local")
print("-" * 70)

contador2 = 100

def incrementar_sin_global():
    """Sin global, crea variable local"""
    contador2 = contador2 + 1  # Esta sería la forma incorrecta
    return contador2

# Esto causaría error porque intenta usar contador2 antes de asignarla
# incrementar_sin_global()

# Forma correcta sin global:
def incrementar_bien(valor):
    """Usa parámetro en lugar de global"""
    return valor + 1

print(f"Contador original: {contador2}")
resultado = incrementar_bien(contador2)
print(f"Después de incrementar: {resultado}")
print(f"Contador original sin cambios: {contador2}")
print()

# ============================================================================
# EJEMPLO 5: Scope anidado (Enclosing)
# ============================================================================
print("5. Scope Anidado")
print("-" * 70)

x = "global"

def funcion_exterior():
    """Función exterior"""
    x = "enclosing"
    print(f"En exterior: {x}")
    
    def funcion_interior():
        """Función anidada dentro de exterior"""
        x = "local"
        print(f"En interior: {x}")
    
    funcion_interior()
    print(f"De vuelta en exterior: {x}")

funcion_exterior()
print(f"En global: {x}")
print()

# ============================================================================
# EJEMPLO 6: Acceder a variable de función exterior
# ============================================================================
print("6. Acceder a variable de función exterior")
print("-" * 70)

def funcion_exterior2():
    """Función exterior"""
    mensaje = "Hola desde exterior"
    
    def funcion_interior2():
        """Accede a variable de función exterior"""
        print(mensaje)  # Puede acceder a variable de exterior
    
    funcion_interior2()

funcion_exterior2()
print()

# ============================================================================
# EJEMPLO 7: Nonlocal (para modificar variable de exterior)
# ============================================================================
print("7. Nonlocal - Modificar variable de función exterior")
print("-" * 70)

def contador_fabricador():
    """Crea un contador usando closures"""
    count = 0
    
    def incrementar():
        nonlocal count  # Declarar que voy a modificar count de exterior
        count = count + 1
        return count
    
    return incrementar

mi_contador = contador_fabricador()
print(f"Primera llamada: {mi_contador()}")
print(f"Segunda llamada: {mi_contador()}")
print(f"Tercera llamada: {mi_contador()}")
print()

# ============================================================================
# EJEMPLO 8: Regla LEGB - Orden de búsqueda
# ============================================================================
print("8. Regla LEGB")
print("-" * 70)
print("""
LEGB significa:
L - Local: Variable en la función actual
E - Enclosing: Variable en función exterior
G - Global: Variable en el módulo
B - Built-in: Variables built-in de Python

Python busca en este orden: L → E → G → B
""")

# Demostración
def mostrar_regla_legb():
    b_local = "Local"
    
    def interior():
        # Primero busca en Local (interior)
        # Si no está, busca en Enclosing (mostrar_regla_legb)
        # Si no está, busca en Global
        # Si no está, busca en Built-in
        print(f"Variable local: {b_local}")
    
    interior()

mostrar_regla_legb()
print()

# ============================================================================
# EJEMPLO 9: Mejor práctica - Evitar globals
# ============================================================================
print("9. Buena Práctica - Usar parámetros en lugar de global")
print("-" * 70)

# Evitar esto:
valor_global = 10

def incrementar_mal():
    global valor_global
    valor_global += 1

# Hacer esto en su lugar:
def incrementar_bien2(valor):
    """Mejor: retorna nuevo valor"""
    return valor + 1

valor = 10
print(f"Valor original: {valor}")
valor = incrementar_bien2(valor)
print(f"Valor actualizado: {valor}")
print()

# ============================================================================
# EJEMPLO 10: Shadowing (sombreado)
# ============================================================================
print("10. Shadowing - Variable local oculta global")
print("-" * 70)

nombre = "Global"

def mostrar_nombre():
    nombre = "Local"  # Esta variable LOCAL oculta la GLOBAL
    print(f"Dentro de la función: {nombre}")

mostrar_nombre()
print(f"Fuera de la función: {nombre}")
print()

print("=" * 70)
print("FIN - Entendimiento completo de scope")
print("=" * 70)

