#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Biblioteca - Diseño Top-Down - Semana 12

Ejemplo complejo de descomposición TOP-DOWN.
"""

# ============================================================================
# NIVEL 1: FUNCIÓN PRINCIPAL
# ============================================================================

def sistema_biblioteca():
    """Función principal: controla todo el sistema"""
    biblioteca = crear_biblioteca()
    menu_principal(biblioteca)

# ============================================================================
# NIVEL 2: FUNCIONES DE ALTO NIVEL
# ============================================================================

def crear_biblioteca():
    """Crea la estructura de datos de la biblioteca"""
    return {
        "libros": [],
        "prestamos": []
    }

def menu_principal(biblioteca):
    """Muestra el menú principal"""
    while True:
        print("\n" + "="*40)
        print("SISTEMA DE BIBLIOTECA")
        print("="*40)
        print("1. Gestión de libros")
        print("2. Gestión de préstamos")
        print("3. Reportes")
        print("4. Salir")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            menu_libros(biblioteca)
        elif opcion == "2":
            menu_prestamos(biblioteca)
        elif opcion == "3":
            mostrar_reportes(biblioteca)
        elif opcion == "4":
            break

def menu_libros(biblioteca):
    """Menú de gestión de libros"""
    while True:
        print("\n--- Gestión de Libros ---")
        print("1. Agregar libro")
        print("2. Buscar libro")
        print("3. Listar libros")
        print("4. Volver")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            agregar_libro(biblioteca, titulo, autor)
            print("Libro agregado")
        elif opcion == "2":
            titulo = input("Título a buscar: ")
            buscar_mostrar(biblioteca, titulo)
        elif opcion == "3":
            listar_libros(biblioteca)
        elif opcion == "4":
            break

def menu_prestamos(biblioteca):
    """Menú de gestión de préstamos"""
    while True:
        print("\n--- Gestión de Préstamos ---")
        print("1. Prestar libro")
        print("2. Devolver libro")
        print("3. Volver")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            titulo = input("Título del libro: ")
            usuario = input("Nombre de usuario: ")
            prestar_libro(biblioteca, titulo, usuario)
        elif opcion == "2":
            titulo = input("Título del libro: ")
            devolver_libro(biblioteca, titulo)
        elif opcion == "3":
            break

# ============================================================================
# NIVEL 3: FUNCIONES DE GESTIÓN DE LIBROS
# ============================================================================

def agregar_libro(biblioteca, titulo, autor):
    """Agrega un libro a la biblioteca"""
    libro = {
        "id": len(biblioteca["libros"]) + 1,
        "titulo": titulo,
        "autor": autor,
        "disponible": True
    }
    biblioteca["libros"].append(libro)

def buscar_libro(biblioteca, titulo):
    """Busca un libro por título"""
    for libro in biblioteca["libros"]:
        if libro["titulo"].lower() == titulo.lower():
            return libro
    return None

def buscar_mostrar(biblioteca, titulo):
    """Busca y muestra un libro"""
    libro = buscar_libro(biblioteca, titulo)
    if libro:
        print(f"\nTítulo: {libro['titulo']}")
        print(f"Autor: {libro['autor']}")
        print(f"Estado: {'Disponible' if libro['disponible'] else 'Prestado'}")
    else:
        print("Libro no encontrado")

def listar_libros(biblioteca):
    """Lista todos los libros"""
    if not biblioteca["libros"]:
        print("No hay libros")
        return
    
    print("\n" + "="*50)
    for libro in biblioteca["libros"]:
        estado = "✓" if libro["disponible"] else "✗"
        print(f"{estado} {libro['titulo']} - {libro['autor']}")
    print("="*50)

# ============================================================================
# NIVEL 3: FUNCIONES DE GESTIÓN DE PRÉSTAMOS
# ============================================================================

def prestar_libro(biblioteca, titulo, usuario):
    """Presta un libro a un usuario"""
    libro = buscar_libro(biblioteca, titulo)
    
    if not libro:
        print("Libro no existe")
        return
    
    if not libro["disponible"]:
        print("Libro no está disponible")
        return
    
    libro["disponible"] = False
    
    prestamo = {
        "id": len(biblioteca["prestamos"]) + 1,
        "libro_id": libro["id"],
        "usuario": usuario,
        "estado": "activo"
    }
    
    biblioteca["prestamos"].append(prestamo)
    print(f"Préstamo registrado para {usuario}")

def devolver_libro(biblioteca, titulo):
    """Devuelve un libro a la biblioteca"""
    libro = buscar_libro(biblioteca, titulo)
    
    if not libro:
        print("Libro no existe")
        return
    
    libro["disponible"] = True
    
    # Marcar préstamo como devuelto
    for prestamo in biblioteca["prestamos"]:
        if prestamo["libro_id"] == libro["id"] and prestamo["estado"] == "activo":
            prestamo["estado"] = "devuelto"
            break
    
    print("Libro devuelto")

# ============================================================================
# NIVEL 3: FUNCIONES DE REPORTES
# ============================================================================

def mostrar_reportes(biblioteca):
    """Muestra reportes de la biblioteca"""
    disponibles = sum(1 for l in biblioteca["libros"] if l["disponible"])
    prestados = len(biblioteca["libros"]) - disponibles
    
    print("\n" + "="*50)
    print("REPORTES DE BIBLIOTECA")
    print("="*50)
    print(f"Total de libros: {len(biblioteca['libros'])}")
    print(f"Disponibles: {disponibles}")
    print(f"Prestados: {prestados}")
    print(f"Total de préstamos: {len(biblioteca['prestamos'])}")
    print("="*50)

# ============================================================================
# PROGRAMA
# ============================================================================

if __name__ == "__main__":
    sistema_biblioteca()
    print("Gracias por usar el sistema de biblioteca")

