#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quiz Interactivo - Semana 11

Juego de preguntas con puntuación.
Ejemplo de diseño modular.
"""

# ============================================================================
# FUNCIONES DE DATOS
# ============================================================================

def crear_quiz():
    """Crea la lista de preguntas"""
    return [
        {
            "pregunta": "¿Cuál es la capital de Francia?",
            "opciones": ["Londres", "París", "Berlín", "Madrid"],
            "respuesta_correcta": "París"
        },
        {
            "pregunta": "¿2 + 2 es igual a?",
            "opciones": ["3", "4", "5", "6"],
            "respuesta_correcta": "4"
        },
        {
            "pregunta": "¿Cuál es el planeta más grande?",
            "opciones": ["Tierra", "Marte", "Júpiter", "Saturno"],
            "respuesta_correcta": "Júpiter"
        },
        {
            "pregunta": "¿En qué año terminó la Segunda Guerra Mundial?",
            "opciones": ["1943", "1944", "1945", "1946"],
            "respuesta_correcta": "1945"
        },
        {
            "pregunta": "¿Cuál es el idioma más hablado del mundo?",
            "opciones": ["Español", "Inglés", "Mandarín", "Hindi"],
            "respuesta_correcta": "Mandarín"
        }
    ]

# ============================================================================
# FUNCIONES DE PRESENTACIÓN
# ============================================================================

def mostrar_pregunta(pregunta_obj, numero):
    """Muestra una pregunta con opciones"""
    print(f"\nPregunta {numero}: {pregunta_obj['pregunta']}")
    for i, opcion in enumerate(pregunta_obj['opciones'], 1):
        print(f"  {i}. {opcion}")

def obtener_respuesta_usuario(opciones_validas):
    """Obtiene y valida la respuesta del usuario"""
    while True:
        respuesta = input("\nTu respuesta: ").strip()
        if respuesta in opciones_validas:
            return respuesta
        print("Opción inválida, intenta de nuevo")

# ============================================================================
# FUNCIONES DE LÓGICA
# ============================================================================

def validar_respuesta(respuesta_usuario, respuesta_correcta):
    """Valida si la respuesta es correcta"""
    return respuesta_usuario.lower() == respuesta_correcta.lower()

def procesar_pregunta(pregunta_obj, numero):
    """Procesa una pregunta y retorna si fue correcta"""
    mostrar_pregunta(pregunta_obj, numero)
    opciones_validas = pregunta_obj['opciones']
    respuesta_usuario = obtener_respuesta_usuario(opciones_validas)
    
    es_correcta = validar_respuesta(respuesta_usuario, pregunta_obj['respuesta_correcta'])
    
    if es_correcta:
        print("✓ ¡Correcto!")
    else:
        print(f"✗ Incorrecto. La respuesta es: {pregunta_obj['respuesta_correcta']}")
    
    return es_correcta

# ============================================================================
# FUNCIONES DE PUNTUACIÓN
# ============================================================================

def calcular_porcentaje(puntos, total):
    """Calcula el porcentaje"""
    if total == 0:
        return 0
    return (puntos / total) * 100

def obtener_calificacion(porcentaje):
    """Retorna una calificación basada en porcentaje"""
    if porcentaje >= 90:
        return "A - Excelente"
    elif porcentaje >= 80:
        return "B - Muy Bien"
    elif porcentaje >= 70:
        return "C - Bien"
    elif porcentaje >= 60:
        return "D - Satisfactorio"
    else:
        return "F - Reprobado"

# ============================================================================
# FUNCIONES DE RESULTADOS
# ============================================================================

def mostrar_resultados(puntos, total):
    """Muestra los resultados finales"""
    porcentaje = calcular_porcentaje(puntos, total)
    calificacion = obtener_calificacion(porcentaje)
    
    print("\n" + "="*50)
    print("RESULTADOS DEL QUIZ")
    print("="*50)
    print(f"Respuestas correctas: {puntos}/{total}")
    print(f"Porcentaje: {porcentaje:.1f}%")
    print(f"Calificación: {calificacion}")
    print("="*50)

# ============================================================================
# PROGRAMA PRINCIPAL
# ============================================================================

def ejecutar_quiz():
    """Ejecuta el quiz completo"""
    quiz = crear_quiz()
    puntos = 0
    
    print("="*50)
    print("BIENVENIDO AL QUIZ")
    print("="*50)
    print(f"Total de preguntas: {len(quiz)}")
    print("Responde lo mejor que puedas\n")
    
    for i, pregunta in enumerate(quiz, 1):
        if procesar_pregunta(pregunta, i):
            puntos += 1
    
    mostrar_resultados(puntos, len(quiz))

if __name__ == "__main__":
    ejecutar_quiz()
    
    # Opción de repetir
    if input("\n¿Deseas intentar de nuevo? (s/n): ").lower() == "s":
        ejecutar_quiz()
    
    print("Gracias por jugar. ¡Hasta luego!")

