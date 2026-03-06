# ================================================================
# SEMANA 15 - CLASE A: IMPLEMENTACIÓN INCREMENTAL
# ================================================================
# Tema: Construir y probar función por función
# Duración: 50 minutos de live coding
# Herramienta recomendada: Python Tutor o VSCode
# 
# Objetivo: Ver cómo probar cada función individualmente
# reduce bugs y aumenta confianza
# ================================================================

print("="*70)
print("SEMANA 15 - CLASE A: DESARROLLO INCREMENTAL")
print("="*70)
print("""
ESTRATEGIA:
1. Escribir función
2. Probarla INMEDIATAMENTE
3. Pasar a la siguiente
4. Al final, integrar todo

VENTAJA: Si algo falla, sabes exactamente qué función es.
""")

# === FUNCIÓN 1: CALCULAR PROMEDIO ===
print("\n" + "-"*70)
print("PASO 1: Función calcular_promedio()")
print("-"*70)

def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

# PRUEBAS INMEDIATAS
print("Pruebas:")
assert calcular_promedio([85, 90, 88]) == 87.66666666, "Fallo: promedio normal"
assert calcular_promedio([]) == 0, "Fallo: lista vacía"
assert calcular_promedio([100]) == 100, "Fallo: una nota"
print("✓ Todas las pruebas pasaron para calcular_promedio()")


# === FUNCIÓN 2: OBTENER ESTADO ===
print("\n" + "-"*70)
print("PASO 2: Función obtener_estado()")
print("-"*70)

def obtener_estado(promedio):
    """Determina si aprobó o reprobó"""
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"

# PRUEBAS INMEDIATAS
print("Pruebas:")
assert obtener_estado(85) == "Aprobado", "Fallo: 85 debería ser Aprobado"
assert obtener_estado(70) == "Aprobado", "Fallo: 70 es el límite"
assert obtener_estado(69) == "Reprobado", "Fallo: 69 debería ser Reprobado"
assert obtener_estado(0) == "Reprobado", "Fallo: 0 debería ser Reprobado"
print("✓ Todas las pruebas pasaron para obtener_estado()")


# === FUNCIÓN 3: VALIDADOR DE NOTAS ===
print("\n" + "-"*70)
print("PASO 3: Función es_nota_valida()")
print("-"*70)

def es_nota_valida(nota):
    """Valida que la nota esté entre 0 y 100"""
    try:
        n = float(nota)
        return 0 <= n <= 100
    except ValueError:
        return False

# PRUEBAS INMEDIATAS
print("Pruebas:")
assert es_nota_valida(85), "Fallo: 85 es válida"
assert es_nota_valida("90"), "Fallo: string '90' es válida"
assert es_nota_valida(0), "Fallo: 0 es válida"
assert es_nota_valida(100), "Fallo: 100 es válida"
assert not es_nota_valida(-5), "Fallo: -5 no es válida"
assert not es_nota_valida(150), "Fallo: 150 no es válida"
assert not es_nota_valida("abc"), "Fallo: 'abc' no es válida"
print("✓ Todas las pruebas pasaron para es_nota_valida()")


# === FUNCIÓN 4: CALCULAR PROMEDIO DEL ESTUDIANTE ===
print("\n" + "-"*70)
print("PASO 4: Función calcular_promedio_estudiante()")
print("-"*70)

def calcular_promedio_estudiante(estudiante):
    """Calcula promedio general de un estudiante"""
    promedios_por_curso = []
    
    for nombre_curso, notas in estudiante["cursos"].items():
        prom_curso = calcular_promedio(notas)
        promedios_por_curso.append(prom_curso)
    
    if len(promedios_por_curso) == 0:
        return 0
    
    return sum(promedios_por_curso) / len(promedios_por_curso)

# PRUEBAS INMEDIATAS
print("Pruebas:")

estudiante_prueba1 = {
    "nombre": "Juan",
    "cursos": {
        "Matemática": [85, 90, 88],
        "Español": [92, 88, 90]
    }
}
promedio1 = calcular_promedio_estudiante(estudiante_prueba1)
print(f"  Promedio de Juan: {promedio1:.2f}")
assert 85 < promedio1 < 92, "Fallo: promedio fuera de rango esperado"

estudiante_prueba2 = {"nombre": "Maria", "cursos": {}}
promedio2 = calcular_promedio_estudiante(estudiante_prueba2)
assert promedio2 == 0, "Fallo: estudiante sin cursos debería tener promedio 0"

print("✓ Todas las pruebas pasaron para calcular_promedio_estudiante()")


# === FUNCIÓN 5: MOSTRAR REPORTE ===
print("\n" + "-"*70)
print("PASO 5: Función mostrar_reporte_estudiante()")
print("-"*70)

def mostrar_reporte_estudiante(estudiante):
    """Muestra reporte del estudiante"""
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    
    print("\n" + "="*60)
    print("REPORTE DEL ESTUDIANTE")
    print("="*60)
    print(f"Nombre: {estudiante['nombre']}")
    
    print("\nNotas por curso:")
    for curso, notas in estudiante["cursos"].items():
        prom = calcular_promedio(notas)
        print(f"  {curso}: {prom:.2f}")
    
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado: {estado}")
    print("="*60)

# PRUEBA INMEDIATA
print("Pruebas:")
print("  Reporte de Juan:")
mostrar_reporte_estudiante(estudiante_prueba1)
print("✓ Función mostrar_reporte_estudiante() funciona")


# === INTEGRACIÓN FINAL ===
print("\n" + "-"*70)
print("PASO 6: INTEGRACIÓN - Crear main()")
print("-"*70)

def main():
    """Función principal"""
    print("\n" + "="*60)
    print("SISTEMA DE REGISTRO - PRUEBA FINAL")
    print("="*60)
    
    # Datos de prueba
    estudiante = {
        "nombre": "Carlos",
        "cursos": {
            "Matemática": [80, 85, 90],
            "Física": [75, 80, 85],
            "Química": [90, 92, 88]
        }
    }
    
    # Procesar
    mostrar_reporte_estudiante(estudiante)
    
    # Resumen
    promedio = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio)
    print(f"\n✓ Sistema funcionando correctamente")
    print(f"✓ Carlos tiene promedio {promedio:.2f} - Estado: {estado}")


# === EJECUTAR ===
if __name__ == "__main__":
    print("\n" + "="*70)
    print("EJECUTANDO SISTEMA COMPLETO")
    print("="*70)
    main()

