#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejemplo Simple de Diseño Top-Down - Semana 12

Problema: Calcular la calificación final de un estudiante
Top-Down: Descomponer en pasos simples
"""

# ============================================================================
# NIVEL 1: FUNCIÓN PRINCIPAL
# ============================================================================

def calcular_calificacion_final():
    """Función principal: orquesta todo el proceso"""
    estudiante = obtener_datos_estudiante()
    calificacion = procesar_calificacion(estudiante)
    mostrar_resultado(estudiante, calificacion)

# ============================================================================
# NIVEL 2: FUNCIONES DE ALTO NIVEL
# ============================================================================

def obtener_datos_estudiante():
    """Obtiene los datos del estudiante"""
    nombre = input("Nombre: ")
    cal1 = float(input("Calificación 1: "))
    cal2 = float(input("Calificación 2: "))
    cal3 = float(input("Calificación 3: "))
    
    return {
        "nombre": nombre,
        "calificaciones": [cal1, cal2, cal3]
    }

def procesar_calificacion(estudiante):
    """Procesa la calificación del estudiante"""
    promedio = calcular_promedio(estudiante["calificaciones"])
    letra = convertir_a_letra(promedio)
    
    return {
        "promedio": promedio,
        "letra": letra,
        "aprobado": letra != "F"
    }

def mostrar_resultado(estudiante, calificacion):
    """Muestra el resultado al usuario"""
    print("\n" + "="*50)
    print(f"Estudiante: {estudiante['nombre']}")
    print(f"Promedio: {calificacion['promedio']:.2f}")
    print(f"Calificación: {calificacion['letra']}")
    print(f"Estado: {'Aprobado' if calificacion['aprobado'] else 'Reprobado'}")
    print("="*50)

# ============================================================================
# NIVEL 3: FUNCIONES DE BAJO NIVEL
# ============================================================================

def calcular_promedio(calificaciones):
    """Calcula el promedio de calificaciones"""
    return sum(calificaciones) / len(calificaciones)

def convertir_a_letra(promedio):
    """Convierte el promedio a letra"""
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

# ============================================================================
# PROGRAMA
# ============================================================================

if __name__ == "__main__":
    print("Sistema de Calificaciones - Diseño Top-Down")
    print("-" * 50)
    calcular_calificacion_final()
    
    while input("\n¿Otro estudiante? (s/n): ").lower() == "s":
        calcular_calificacion_final()
    
    print("Hasta luego")

