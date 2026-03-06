# ================================================================
# SEMANA 11 - CLASE B: SISTEMA DE CALIFICACIONES
# ================================================================
# Tema: Composición de funciones - cada función llama a la anterior
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Thonny
# 
# Objetivo: Ver cómo funciones se encadenan: 
# entrada → transformación 1 → transformación 2 → salida
# ================================================================

# === PASO 1: FUNCIÓN DE ENTRADA ===
# Recolecta datos del usuario

def obtener_calificaciones():
    """Solicita al usuario ingresar calificaciones hasta que escriba 'fin'"""
    print("\nIngresa las calificaciones (números del 0 al 100)")
    print("Escribe 'fin' cuando termines\n")
    
    calificaciones = []
    
    while True:
        entrada = input("Calificación: ")
        
        # Si el usuario escribe 'fin', terminamos
        if entrada.lower() == "fin":
            if len(calificaciones) == 0:
                print("Debes ingresar al menos una calificación")
                continue
            break
        
        try:
            nota = float(entrada)
            
            # Validar rango
            if 0 <= nota <= 100:
                calificaciones.append(nota)
            else:
                print("Error: La calificación debe estar entre 0 y 100")
        
        except ValueError:
            print("Error: Debes ingresar un número válido")
    
    return calificaciones


# === PASO 2: TRANSFORMACIÓN 1 - CALCULAR PROMEDIO ===
# Convierte lista de números en un único promedio

def calcular_promedio(calificaciones):
    """Calcula el promedio de una lista de calificaciones"""
    if len(calificaciones) == 0:
        return 0
    
    # Suma todos los números y divide por la cantidad
    suma_total = sum(calificaciones)
    cantidad = len(calificaciones)
    promedio = suma_total / cantidad
    
    return promedio


# === PASO 3: TRANSFORMACIÓN 2 - ASIGNAR LETRA ===
# Convierte promedio numérico en una letra

def obtener_letra_asignada(promedio):
    """Convierte un promedio numérico a una letra (A, B, C, D, F)"""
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


# === PASO 4: TRANSFORMACIÓN 3 - CREAR DESCRIPCIÓN ===
# Convierte letra en una descripción verbal

def obtener_descripcion(letra):
    """Retorna una descripción verbal para cada letra"""
    descripciones = {
        "A": "¡Excelente!",
        "B": "Muy bien",
        "C": "Aprobado",
        "D": "Aprobado por poco",
        "F": "Reprobado"
    }
    return descripciones.get(letra, "Desconocido")


# === PASO 5: FUNCIÓN DE SALIDA - MOSTRAR RESULTADO ===
# Presenta toda la información de forma bonita

def mostrar_resultado(calificaciones, promedio, letra, descripcion):
    """Imprime un reporte formateado del resultado final"""
    print("\n" + "="*50)
    print("                    RESULTADO FINAL")
    print("="*50)
    print(f"Calificaciones ingresadas: {calificaciones}")
    print(f"Cantidad: {len(calificaciones)}")
    print(f"Promedio: {promedio:.2f}/100")
    print(f"Letra asignada: {letra}")
    print(f"Evaluación: {descripcion}")
    print("="*50 + "\n")


# === PASO 6: FUNCIÓN ORQUESTADORA - main() ===
# Coordina la cadena de transformaciones

def main():
    """Función principal que coordina todo el flujo"""
    
    # PASO 1: Recolectar datos
    calificaciones = obtener_calificaciones()
    
    # PASO 2: Si hay datos, procesamos
    if len(calificaciones) > 0:
        
        # TRANSFORMACIÓN 1: número
        promedio = calcular_promedio(calificaciones)
        print(f"\nPromedio calculado: {promedio:.2f}")
        
        # TRANSFORMACIÓN 2: letra
        letra = obtener_letra_asignada(promedio)
        print(f"Letra asignada: {letra}")
        
        # TRANSFORMACIÓN 3: descripción
        descripcion = obtener_descripcion(letra)
        
        # SALIDA: mostrar todo
        mostrar_resultado(calificaciones, promedio, letra, descripcion)
    
    else:
        print("No se ingresaron calificaciones. Intenta de nuevo.")


# === PASO 7: FUNCIÓN AUXILIAR - ANÁLISIS ADICIONAL ===
# Información extra sobre las calificaciones

def mostrar_analisis(calificaciones, promedio):
    """Muestra análisis estadístico adicional"""
    print("\n" + "="*50)
    print("                    ANÁLISIS ADICIONAL")
    print("="*50)
    print(f"Máxima calificación: {max(calificaciones):.2f}")
    print(f"Mínima calificación: {min(calificaciones):.2f}")
    print(f"Rango: {max(calificaciones) - min(calificaciones):.2f}")
    
    # Contar cuántas están por encima del promedio
    por_encima = [c for c in calificaciones if c > promedio]
    print(f"Calificaciones por encima del promedio: {len(por_encima)}")
    
    print("="*50 + "\n")


# === PASO 8: FLUJO COMPLETO ===
# Versión mejorada que incluye análisis adicional

def main_completo():
    """Versión expandida con análisis adicional"""
    
    calificaciones = obtener_calificaciones()
    
    if len(calificaciones) > 0:
        promedio = calcular_promedio(calificaciones)
        letra = obtener_letra_asignada(promedio)
        descripcion = obtener_descripcion(letra)
        
        # Mostrar resultado principal
        mostrar_resultado(calificaciones, promedio, letra, descripcion)
        
        # NUEVO: Mostrar análisis adicional
        mostrar_analisis(calificaciones, promedio)
    
    else:
        print("No se ingresaron calificaciones.")


# === EJECUTAR ===
if __name__ == "__main__":
    # Descomentar la línea que quieras ejecutar:
    
    # main()           # Versión básica
    main_completo()  # Versión con análisis adicional


# FLUJO VISUAL:
# obtener_calificaciones()
#           ↓
#    [80, 90, 85]
#           ↓
# calcular_promedio()
#           ↓
#        85.0
#           ↓
# obtener_letra_asignada()
#           ↓
#         "B"
#           ↓
# obtener_descripcion()
#           ↓
#       "Muy bien"
#           ↓
# mostrar_resultado()
#           ↓
#     (Imprime resultado bonito)

