#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejemplo de Refinamiento Paso a Paso - Semana 12

Muestra cómo un programa evoluciona de simple a complejo.
"""

# ============================================================================
# VERSIÓN 1: ESTRUCTURA BÁSICA
# ============================================================================
print("="*60)
print("VERSIÓN 1: Estructura Básica")
print("="*60)

def aplicacion_v1():
    """Primera versión: estructura mínima"""
    print("Programa básico")

# aplicacion_v1()

# ============================================================================
# VERSIÓN 2: CON FLUJO
# ============================================================================
print("\n" + "="*60)
print("VERSIÓN 2: Con Flujo")
print("="*60)

def aplicacion_v2():
    """Segunda versión: flujo principal"""
    while True:
        print("\n1. Opción 1")
        print("2. Opción 2")
        print("3. Salir")
        
        opcion = input("Elige: ")
        
        if opcion == "1":
            print("Procesando opción 1...")
        elif opcion == "2":
            print("Procesando opción 2...")
        elif opcion == "3":
            break

# aplicacion_v2()

# ============================================================================
# VERSIÓN 3: CON FUNCIONES
# ============================================================================
print("\n" + "="*60)
print("VERSIÓN 3: Con Funciones")
print("="*60)

def procesar_opcion1_v3():
    """Procesa opción 1"""
    print("Opción 1: Ingresa datos")
    nombre = input("Nombre: ")
    print(f"Hola {nombre}")

def procesar_opcion2_v3():
    """Procesa opción 2"""
    print("Opción 2: Ver datos")
    print("Datos almacenados")

def aplicacion_v3():
    """Tercera versión: con funciones"""
    while True:
        print("\n1. Opción 1")
        print("2. Opción 2")
        print("3. Salir")
        
        opcion = input("Elige: ")
        
        if opcion == "1":
            procesar_opcion1_v3()
        elif opcion == "2":
            procesar_opcion2_v3()
        elif opcion == "3":
            break

# aplicacion_v3()

# ============================================================================
# VERSIÓN 4: CON PERSISTENCIA DE DATOS
# ============================================================================
print("\n" + "="*60)
print("VERSIÓN 4: Con Persistencia de Datos")
print("="*60)

def crear_almacen():
    """Crea almacén de datos"""
    return {"usuarios": []}

def agregar_usuario_v4(almacen, nombre):
    """Agrega un usuario"""
    usuario = {
        "id": len(almacen["usuarios"]) + 1,
        "nombre": nombre
    }
    almacen["usuarios"].append(usuario)
    print(f"Usuario {nombre} agregado (ID: {usuario['id']})")

def listar_usuarios_v4(almacen):
    """Lista usuarios"""
    if not almacen["usuarios"]:
        print("Sin usuarios")
        return
    
    print("\nUsuarios:")
    for usuario in almacen["usuarios"]:
        print(f"  {usuario['id']}. {usuario['nombre']}")

def procesar_opcion1_v4(almacen):
    """Procesa opción 1 en versión 4"""
    nombre = input("Nombre: ")
    agregar_usuario_v4(almacen, nombre)

def procesar_opcion2_v4(almacen):
    """Procesa opción 2 en versión 4"""
    listar_usuarios_v4(almacen)

def aplicacion_v4():
    """Cuarta versión: con persistencia"""
    almacen = crear_almacen()
    
    while True:
        print("\n1. Agregar usuario")
        print("2. Listar usuarios")
        print("3. Salir")
        
        opcion = input("Elige: ")
        
        if opcion == "1":
            procesar_opcion1_v4(almacen)
        elif opcion == "2":
            procesar_opcion2_v4(almacen)
        elif opcion == "3":
            break

# ============================================================================
# DEMOSTRACIÓN
# ============================================================================

print("\nEjecutando Versión 4 (Complete):\n")
aplicacion_v4()

print("\n" + "="*60)
print("FIN - Vimos cómo un programa crece por refinamientos")
print("="*60)

