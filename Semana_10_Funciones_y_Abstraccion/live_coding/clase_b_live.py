# ================================================================
# SEMANA 10 - CLASE B: LA CAJA NEGRA (Funciones como Máquinas)
# ================================================================
# Tema: Construir 4 funciones diferentes con distintas combinaciones
#       de parámetros y returns
# Duración: 50 minutos de live coding
# Herramienta recomendada: Python Tutor o VSCode
# 
# Objetivo: Entender que una función es una "transformación"
# que recibe entrada(s) y produce salida(s)
# ================================================================

# === FUNCIÓN 1: UNO PARÁMETRO, UN RETURN (MÁS COMÚN) ===
# Patrón: x → [LÓGICA] → resultado

def cuadrado(numero):
    """Retorna el cuadrado de un número"""
    return numero * numero

# Pruebas:
print("=== FUNCIÓN 1: cuadrado ===")
print(f"cuadrado(5) = {cuadrado(5)}")      # Esperado: 25
print(f"cuadrado(-3) = {cuadrado(-3)}")    # Esperado: 9


# === FUNCIÓN 2: DOS PARÁMETROS, UN RETURN ===
# Patrón: x, y → [LÓGICA] → resultado

def sumar_y_duplicar(a, b):
    """Suma dos números y luego duplica el resultado"""
    suma = a + b
    return suma * 2

# Pruebas:
print("\n=== FUNCIÓN 2: sumar_y_duplicar ===")
print(f"sumar_y_duplicar(3, 5) = {sumar_y_duplicar(3, 5)}")  # Esperado: (3+5)*2 = 16
print(f"sumar_y_duplicar(10, 2) = {sumar_y_duplicar(10, 2)}")  # Esperado: (10+2)*2 = 24


# === FUNCIÓN 3: UN PARÁMETRO, MÚLTIPLES OPERACIONES, UN RETURN ===
# Patrón: x → [LÓGICA COMPLEJA] → resultado

def analizar_numero(numero):
    """Retorna un diccionario con propiedades del número"""
    es_par = numero % 2 == 0
    es_positivo = numero > 0
    cuadrado = numero * numero
    
    # Retornamos un diccionario con múltiples valores
    return {
        "valor": numero,
        "es_par": es_par,
        "es_positivo": es_positivo,
        "cuadrado": cuadrado
    }

# Pruebas:
print("\n=== FUNCIÓN 3: analizar_numero ===")
resultado = analizar_numero(4)
print(f"Análisis del 4: {resultado}")
# Esperado: {'valor': 4, 'es_par': True, 'es_positivo': True, 'cuadrado': 16}

resultado = analizar_numero(-7)
print(f"Análisis del -7: {resultado}")
# Esperado: {'valor': -7, 'es_par': False, 'es_positivo': False, 'cuadrado': 49}


# === FUNCIÓN 4: UN PARÁMETRO (LISTA), RETORNA MÚLTIPLES VALORES ===
# Patrón: lista → [PROCESAMIENTO] → valores transformados

def estadisticas_lista(numeros):
    """Calcula suma, promedio, máximo y mínimo de una lista"""
    if len(numeros) == 0:
        return None
    
    suma = sum(numeros)
    promedio = suma / len(numeros)
    maximo = max(numeros)
    minimo = min(numeros)
    
    # Retornamos un diccionario con varias estadísticas
    return {
        "suma": suma,
        "promedio": promedio,
        "máximo": maximo,
        "mínimo": minimo,
        "cantidad": len(numeros)
    }

# Pruebas:
print("\n=== FUNCIÓN 4: estadisticas_lista ===")
datos = [1, 5, 3, 9, 2]
stats = estadisticas_lista(datos)
print(f"Estadísticas de {datos}:")
print(f"  Suma: {stats['suma']}")
print(f"  Promedio: {stats['promedio']}")
print(f"  Máximo: {stats['máximo']}")
print(f"  Mínimo: {stats['mínimo']}")

# Esperado:
# Suma: 20
# Promedio: 4.0
# Máximo: 9
# Mínimo: 1


# === PASO FINAL: COMPOSICIÓN DE FUNCIONES ===
# Funciones pequeñas se pueden combinar en funciones mayores

def procesar_numeros(numeros):
    """Procesa una lista: analiza cada número y resume estadísticas"""
    print("\n=== Análisis detallado de cada número ===")
    for num in numeros:
        info = analizar_numero(num)
        print(f"  {num}: par={info['es_par']}, positivo={info['es_positivo']}")
    
    print("\n=== Estadísticas generales ===")
    stats = estadisticas_lista(numeros)
    print(f"  Promedio: {stats['promedio']}")
    print(f"  Máximo: {stats['máximo']}")

# Prueba:
print("\n=== COMPOSICIÓN DE FUNCIONES ===")
procesar_numeros([2, 5, -3, 8])

