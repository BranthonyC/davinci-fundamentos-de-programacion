#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Calificaciones - Semana 11

Ejemplo de problema pequeño resuelto con funciones.
Demuestra pensamiento modular.
"""

# ============================================================================
# FUNCIONES DE ENTRADA
# ============================================================================

def obtener_nombre_estudiante():
    """Obtiene el nombre del estudiante"""
    return input("Nombre del estudiante: ")

def obtener_calificaciones():
    """Obtiene las 3 calificaciones"""
    calificaciones = []
    for i in range(3):
        while True:
            try:
                cal = float(input(f"Calificación {i+1} (0-100): "))
                if 0 <= cal <= 100:
                    calificaciones.append(cal)
                    break
                print("Debe estar entre 0 y 100")
            except ValueError:
                print("Ingresa un número válido")
    return calificaciones

# ============================================================================
# FUNCIONES DE PROCESAMIENTO
# ============================================================================

def calcular_promedio(calificaciones):
    """Calcula el promedio"""
    return sum(calificaciones) / len(calificaciones)

def determinar_letra(promedio):
    """Convierte promedio a letra"""
    if promedio >= 90:
        return "A"
    elif promedio >= 80:
        return "B"
    elif promedio >= 70:
        return "C"
    elif promedio >= 60:
        return "D"
    else:
        return "F"

def determinar_estado(letra):
    """Determina si aprobó o reprobó"""
    return "Aprobado" if letra != "F" else "Reprobado"

def obtener_comentario(promedio):
    """Retorna un comentario según el desempeño"""
    if promedio >= 95:
        return "¡Excelente desempeño!"
    elif promedio >= 80:
        return "Buen trabajo"
    elif promedio >= 70:
        return "Satisfactorio"
    elif promedio >= 60:
        return "Debe mejorar"
    else:
        return "Necesita ayuda académica"

# ============================================================================
# FUNCIONES DE SALIDA
# ============================================================================

def mostrar_resultado(nombre, promedio, letra, estado, comentario):
    """Muestra el reporte final"""
    print("\n" + "="*50)
    print("REPORTE DE CALIFICACIONES")
    print("="*50)
    print(f"Estudiante: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Calificación: {letra}")
    print(f"Estado: {estado}")
    print(f"Comentario: {comentario}")
    print("="*50)

def procesar_estudiante():
    """Procesa un estudiante completo"""
    # Entrada
    nombre = obtener_nombre_estudiante()
    calificaciones = obtener_calificaciones()
    
    # Procesamiento
    promedio = calcular_promedio(calificaciones)
    letra = determinar_letra(promedio)
    estado = determinar_estado(letra)
    comentario = obtener_comentario(promedio)
    
    # Salida
    mostrar_resultado(nombre, promedio, letra, estado, comentario)

# ============================================================================
# PROGRAMA PRINCIPAL
# ============================================================================

if __name__ == "__main__":
    print("SISTEMA DE CALIFICACIONES")
    procesar_estudiante()
    
    # Preguntar si procesar otro estudiante
    while input("\n¿Otro estudiante? (s/n): ").lower() == "s":
        procesar_estudiante()
    
    print("\nHasta luego")

