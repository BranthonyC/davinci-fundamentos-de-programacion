"""
CONVERSOR DE CALIFICACIÓN NUMÉRICA A LETRA
============================================
Programa que convierte una calificación numérica (0-100)
a su equivalente en letra (A, B, C, D, F) usando condicionales.

Escala de Calificación:
- A: 90-100 (Excelente)
- B: 80-89 (Bueno)
- C: 70-79 (Satisfactorio)
- D: 60-69 (Mínimo aprobatorio)
- F: 0-59 (Desaprobado)

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar estructuras condicionales (if/elif/else)
"""

print("=" * 70)
print("CONVERSOR DE CALIFICACIONES NUMÉRICAS A LETRA")
print("=" * 70)

# ============================================================================
# ENTRADA: Solicitar calificación numérica
# ============================================================================

print("\nEscala de calificación:")
print("  A: 90 - 100 (Excelente)")
print("  B: 80 - 89  (Bueno)")
print("  C: 70 - 79  (Satisfactorio)")
print("  D: 60 - 69  (Mínimo aprobatorio)")
print("  F: 0 - 59   (Desaprobado)")

# Pedir al usuario la calificación
calificacion = float(input("\nIngresa la calificación numérica (0-100): "))

# ============================================================================
# VALIDACIÓN: Verificar que la calificación esté en rango válido
# ============================================================================

if calificacion < 0 or calificacion > 100:
    print(f"\nError: La calificación {calificacion} está fuera de rango.")
    print("Por favor, ingresa un valor entre 0 y 100.")
else:
    # ========================================================================
    # PROCESAMIENTO: Determinar la letra según la calificación
    # ========================================================================
    
    # Estructura if-elif-else para clasificar la calificación
    if calificacion >= 90:
        letra = "A"
        descripcion = "Excelente"
        desempen = "Sobresaliente"
    elif calificacion >= 80:
        letra = "B"
        descripcion = "Bueno"
        desempen = "Sobre el promedio"
    elif calificacion >= 70:
        letra = "C"
        descripcion = "Satisfactorio"
        desempen = "Promedio"
    elif calificacion >= 60:
        letra = "D"
        descripcion = "Mínimo aprobatorio"
        desempen = "Bajo el promedio"
    else:
        letra = "F"
        descripcion = "Desaprobado"
        desempen = "Insuficiente"
    
    # ========================================================================
    # SALIDA: Mostrar resultados detallados
    # ========================================================================
    
    print("\n" + "=" * 70)
    print("RESULTADO DE LA CALIFICACIÓN")
    print("=" * 70)
    
    # Mostrar información en formato tabular
    print(f"\nCalificación Numérica:  {calificacion:.2f}")
    print(f"Letra Equivalente:      {letra}")
    print(f"Descripción:            {descripcion}")
    print(f"Desempeño:              {desempen}")
    
    # Información adicional según la letra
    print("\n" + "-" * 70)
    
    if letra == "A":
        print("¡Excelente trabajo! Mantén este nivel de desempeño.")
        print("Recomendación: Considera opciones de honor o reconocimiento.")
    elif letra == "B":
        print("Buen trabajo. Esfuerzo noticeable y satisfactorio.")
        print("Recomendación: Pequeños ajustes podrían mejorar tu desempeño.")
    elif letra == "C":
        print("Desempeño satisfactorio. Cumples con los estándares básicos.")
        print("Recomendación: Aumenta tu dedicación para mejorar.")
    elif letra == "D":
        print("Desempeño mínimo. Apenas cumples los requisitos.")
        print("Recomendación: Dedicación mayor es necesaria para mejorar.")
    else:  # F
        print("Desempeño insuficiente. No cumples con los estándares.")
        print("Recomendación: Recuperación necesaria. Busca tutoría.")
    
    # ========================================================================
    # INFORMACIÓN CONTEXTUAL
    # ========================================================================
    
    print("\n" + "-" * 70)
    
    # Determinar cuántos puntos faltan/sobran para siguiente letra
    if letra != "A":
        puntos_faltantes = 90 - calificacion if letra == "F" else (
            80 - calificacion if letra == "D" else (
                70 - calificacion if letra == "C" else 60 - calificacion
            )
        )
        if puntos_faltantes > 0:
            print(f"Puntos faltantes para siguiente letra: {puntos_faltantes:.2f}")
    
    if letra != "F":
        # Rango de la letra actual
        if letra == "A":
            rango = "90 - 100"
        elif letra == "B":
            rango = "80 - 89"
        elif letra == "C":
            rango = "70 - 79"
        else:  # D
            rango = "60 - 69"
        
        # Posición dentro del rango
        if letra == "A":
            minimo = 90
            diferencia = calificacion - minimo
        elif letra == "B":
            minimo = 80
            diferencia = calificacion - minimo
        elif letra == "C":
            minimo = 70
            diferencia = calificacion - minimo
        else:  # D
            minimo = 60
            diferencia = calificacion - minimo
        
        print(f"Posición en rango [{rango}]: {diferencia:.2f} puntos arriba del mínimo")
    
    print("\n" + "=" * 70)

# ============================================================================
# CIERRE DEL PROGRAMA
# ============================================================================

print("¡Gracias por usar el conversor de calificaciones!")
print("=" * 70)
