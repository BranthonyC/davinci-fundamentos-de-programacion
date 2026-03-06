# ====================================================================
# CLASE EN VIVO - Semana 2, Clase A
# Tema: Introducción a los Algoritmos - Algoritmo de la Mañana
# Duración: 50 minutos de live coding
# Herramienta recomendada: Thonny + Excalidraw (para diagrama)
# ====================================================================

# Los estudiantes aprenderán qué es un ALGORITMO:
# "Una serie de pasos ordenados para resolver un problema"
# Entenderán:
# - Pseudocódigo
# - Eficiencia
# - Optimización
# - Pasos secuenciales

print("=" * 70)
print("ALGORITMO DE LA MAÑANA - INTRODUCCIÓN A ALGORITMOS")
print("=" * 70 + "\n")

# === PASO 1: Definir qué es un algoritmo ===
# Duración: 8 minutos

print("¿QUÉ ES UN ALGORITMO?")
print("-" * 70)
print("Un algoritmo es una serie de pasos claros y ordenados para resolver")
print("un problema o completar una tarea.")
print("\nEjemplos de algoritmos en la vida real:")
print("  - Receta de cocina")
print("  - Instrucciones para llegar a un lugar")
print("  - Rutina de la mañana")
print("  - Pasos para resolver una ecuación matemática")
print("\nCaracterísticas de un buen algoritmo:")
print("  1. Claro - cada paso es específico")
print("  2. Completo - no falta ningún paso")
print("  3. Correcto - resuelve el problema")
print("  4. Eficiente - usa menos recursos (tiempo, pasos)")

# === PASO 2: Tu rutina de la mañana en PSEUDOCÓDIGO ===
# Duración: 12 minutos

print("\n\n" + "=" * 70)
print("MI RUTINA DE LA MAÑANA (EN PSEUDOCÓDIGO)")
print("=" * 70 + "\n")

print("VERSIÓN 1 - Detallada:")
print("-" * 70)

rutina_detallada = [
    "1. Abrir los ojos",
    "2. Permanecer en cama 2 minutos",
    "3. Levantarme de la cama",
    "4. Poner los pies en el suelo",
    "5. Ir al baño",
    "6. Cerrar la puerta",
    "7. Cepillarme los dientes",
    "8. Lavarme la cara",
    "9. Ir a la ducha",
    "10. Ducharme (10 minutos)",
    "11. Secarme",
    "12. Volver a la habitación",
    "13. Abrir el armario",
    "14. Buscar ropa",
    "15. Ponerme la ropa",
    "16. Ir a la cocina",
    "17. Poner agua a calentar",
    "18. Esperar a que hierva",
    "19. Hacer café",
    "20. Hacer tostadas",
    "21. Esperar a que se calienten",
    "22. Desayunar",
]

for paso in rutina_detallada:
    print(paso)

print(f"\nTotal: {len(rutina_detallada)} pasos")
print(f"Tiempo estimado: 60 minutos")

# === PASO 3: Contar tiempo por paso ===
# Duración: 5 minutos

tiempo_total = 60
promedio_por_paso = tiempo_total / len(rutina_detallada)

print(f"\nPromedio de tiempo por paso: {promedio_por_paso:.1f} minutos")

# === PASO 4: Identificar ineficiencias ===
# Duración: 10 minutos

print("\n\n" + "=" * 70)
print("ANÁLISIS DE EFICIENCIA - ¿DÓNDE PIERDO TIEMPO?")
print("=" * 70 + "\n")

ineficiencias = {
    "Buscar ropa": {
        "tiempo": 10,
        "descripción": "Abro el armario y no encuentro ropa limpia rápidamente"
    },
    "Esperar a que hierva el agua": {
        "tiempo": 5,
        "descripción": "No hago nada mientras espero"
    },
    "Esperar a que se calienten las tostadas": {
        "tiempo": 3,
        "descripción": "No hago nada mientras espero"
    },
    "Permanecer en cama": {
        "tiempo": 2,
        "descripción": "Pierdo tiempo sin propósito al despertar"
    }
}

print("Ineficiencias identificadas:")
tiempo_perdido = 0

for i, (tarea, info) in enumerate(ineficiencias.items(), 1):
    print(f"\n{i}. {tarea}: {info['tiempo']} minutos")
    print(f"   Razón: {info['descripción']}")
    tiempo_perdido += info['tiempo']

print(f"\nTiempo perdido total: {tiempo_perdido} minutos")

# === PASO 5: Crear versión OPTIMIZADA ===
# Duración: 10 minutos

print("\n\n" + "=" * 70)
print("RUTINA OPTIMIZADA - ¿CÓMO MEJORO?")
print("=" * 70 + "\n")

optimizaciones = {
    "Preparar ropa la noche anterior": {
        "ahorro": 8,
        "cómo": "Escolho ropa el día anterior, lista para ponerse"
    },
    "Paralelismo: Poner agua mientras me ducho": {
        "ahorro": 3,
        "cómo": "El agua hierve durante los 10 minutos de ducha"
    },
    "Paralelismo: Poner tostadas mientras me visto": {
        "ahorro": 2,
        "cómo": "Las tostadas se calientan mientras me pongo ropa"
    },
    "Levantarme inmediatamente": {
        "ahorro": 2,
        "cómo": "No me quedo en la cama, me levanto de una vez"
    }
}

print("Optimizaciones propuestas:")
total_ahorro = 0

for i, (optimizacion, info) in enumerate(optimizaciones.items(), 1):
    print(f"\n{i}. {optimizacion}")
    print(f"   Ahorro: {info['ahorro']} minutos")
    print(f"   Cómo: {info['cómo']}")
    total_ahorro += info['ahorro']

print(f"\n" + "-" * 70)
print(f"Ahorro total: {total_ahorro} minutos")
print(f"Nuevo tiempo: {tiempo_total - total_ahorro} minutos (desde {tiempo_total} minutos)")

# === PASO 6: Rutina optimizada en CÓDIGO ===
# Duración: 8 minutos

print("\n\n" + "=" * 70)
print("ALGORITMO OPTIMIZADO EN PYTHON")
print("=" * 70 + "\n")

def rutina_optimizada():
    """Simula la rutina matutina optimizada"""
    
    pasos = [
        "Abrir los ojos",
        "Levantarme inmediatamente",
        "Ir al baño (preparado de noche)",
        "Cepillarme dientes",
        "Ducharme (10 min) - El agua está hirviendo en paralelo",
        "Volver a habitación (ropa ya está lista)",
        "Ponerme ropa",
        "Ir a la cocina",
        "Hacer café (el agua ya está lista)",
        "Poner tostadas",
        "Desayunar (mientras las tostadas se calienta)",
    ]
    
    return pasos

pasos_optimizados = rutina_optimizada()

print("Pasos de la rutina optimizada:")
for i, paso in enumerate(pasos_optimizados, 1):
    print(f"{i}. {paso}")

print(f"\nTotal de pasos: {len(pasos_optimizados)} pasos")
print(f"Tiempo estimado: 35 minutos")

# === PASO 7: Comparación ===
# Duración: 5 minutos

print("\n\n" + "=" * 70)
print("COMPARACIÓN FINAL")
print("=" * 70)

print(f"\nRutina Original:")
print(f"  - Pasos: {len(rutina_detallada)}")
print(f"  - Tiempo: {tiempo_total} minutos")

print(f"\nRutina Optimizada:")
print(f"  - Pasos: {len(pasos_optimizados)}")
print(f"  - Tiempo: 35 minutos")

reduccion_pasos = len(rutina_detallada) - len(pasos_optimizados)
reduccion_tiempo = tiempo_total - 35
eficiencia_porcentaje = (reduccion_tiempo / tiempo_total) * 100

print(f"\nMejoras:")
print(f"  - Pasos reducidos: {reduccion_pasos} pasos ({(reduccion_pasos/len(rutina_detallada))*100:.1f}%)")
print(f"  - Tiempo reducido: {reduccion_tiempo} minutos ({eficiencia_porcentaje:.1f}%)")

# === PASO 8: Permitir que el estudiante ingrese su rutina ===
# Duración: 5 minutos

print("\n\n" + "=" * 70)
print("TU RUTINA DE LA MAÑANA")
print("=" * 70 + "\n")

tu_nombre = input("¿Cuál es tu nombre? ")
tu_tiempo = int(input("¿Cuántos minutos te toma tu rutina matutina? "))
tu_pasos_principales = int(input("¿Cuántos pasos principales tiene tu rutina? "))

print(f"\n{tu_nombre}:")
print(f"  - Tiempo: {tu_tiempo} minutos")
print(f"  - Pasos: {tu_pasos_principales}")

promedio_tu = tu_tiempo / tu_pasos_principales
print(f"  - Promedio por paso: {promedio_tu:.1f} minutos")

# Comparar
print(f"\nComparación con el profesor:")
promedio_prof = tiempo_total / len(rutina_detallada)

if tu_tiempo < tiempo_total:
    diferencia = tiempo_total - tu_tiempo
    print(f"  ¡Eres {diferencia} minutos más rápido que el profesor!")
elif tu_tiempo > tiempo_total:
    diferencia = tu_tiempo - tiempo_total
    print(f"  Podrías ahorrar {diferencia} minutos optimizando tu rutina")
else:
    print(f"  Tienes el mismo tiempo que el profesor")

print("\n" + "=" * 70)
print("CONCLUSIÓN: Los algoritmos pueden optimizarse identificando")
print("ineficiencias y usando paralelismo cuando sea posible.")
print("=" * 70)

