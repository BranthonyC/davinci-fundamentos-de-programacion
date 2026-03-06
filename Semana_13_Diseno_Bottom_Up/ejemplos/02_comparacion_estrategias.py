"""
COMPARACIÓN: TOP-DOWN vs BOTTOM-UP
===================================
Mismo problema (calcular nota final del estudiante) resuelto
con dos estrategias diferentes para comparar enfoque.

Problema: Calcular nota final con ponderación y letra
- Parcial 1: 30%
- Parcial 2: 30%
- Examen Final: 40%

Autor: Curso de Fundamentos de Programación
Propósito: Comparar diseños top-down y bottom-up
"""

# ############################################################################
# ENFOQUE 1: TOP-DOWN (De arriba hacia abajo)
# ############################################################################
# Comienza con la función principal y se descompone

print("=" * 70)
print("ENFOQUE 1: TOP-DOWN")
print("=" * 70)

def procesar_estudiante_topdown(nombre, p1, p2, final):
    """
    Función principal que resuelve el problema completo.
    Se descompone en pasos lógicos.
    """
    
    # Paso 1: Calcular promedio ponderado
    promedio = (p1 * 0.30) + (p2 * 0.30) + (final * 0.40)
    
    # Paso 2: Asignar letra basado en promedio
    if promedio >= 90:
        letra = 'A'
    elif promedio >= 80:
        letra = 'B'
    elif promedio >= 70:
        letra = 'C'
    elif promedio >= 60:
        letra = 'D'
    else:
        letra = 'F'
    
    # Paso 3: Mostrar resultado
    print(f"Estudiante: {nombre}")
    print(f"Parcial 1: {p1}")
    print(f"Parcial 2: {p2}")
    print(f"Examen Final: {final}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Letra: {letra}")
    
    return {'nombre': nombre, 'promedio': promedio, 'letra': letra}

# Prueba TOP-DOWN
resultado1 = procesar_estudiante_topdown("Juan", 85, 90, 88)

# ############################################################################
# ENFOQUE 2: BOTTOM-UP (De abajo hacia arriba)
# ############################################################################
# Construye funciones pequeñas y las combina

print("\n" + "=" * 70)
print("ENFOQUE 2: BOTTOM-UP")
print("=" * 70)

# -------- NIVEL 1: Funciones Primitivas --------

def multiplicar(a, b):
    """Función básica: multiplicación"""
    return a * b

def sumar_tres(a, b, c):
    """Función básica: suma de tres valores"""
    return a + b + c

def comparar_rango(valor, limite_inferior, limite_superior):
    """Función básica: comparación de rango"""
    return limite_inferior <= valor < limite_superior

# -------- NIVEL 2: Funciones Intermedias --------

def calcular_nota_ponderada(p1, p2, final):
    """
    Calcula promedio ponderado.
    Reutiliza: multiplicar, sumar_tres
    """
    nota1_ponderada = multiplicar(p1, 0.30)
    nota2_ponderada = multiplicar(p2, 0.30)
    nota3_ponderada = multiplicar(final, 0.40)
    
    return sumar_tres(nota1_ponderada, nota2_ponderada, nota3_ponderada)

def asignar_letra_por_nota(promedio):
    """
    Asigna letra basada en promedio.
    Reutiliza: comparar_rango
    """
    if comparar_rango(promedio, 90, 101):
        return 'A'
    elif comparar_rango(promedio, 80, 90):
        return 'B'
    elif comparar_rango(promedio, 70, 80):
        return 'C'
    elif comparar_rango(promedio, 60, 70):
        return 'D'
    else:
        return 'F'

def crear_reporte(nombre, p1, p2, final):
    """
    Crea reporte con datos del estudiante.
    Reutiliza: calcular_nota_ponderada, asignar_letra_por_nota
    """
    promedio = calcular_nota_ponderada(p1, p2, final)
    letra = asignar_letra_por_nota(promedio)
    
    return {
        'nombre': nombre,
        'parcial1': p1,
        'parcial2': p2,
        'final': final,
        'promedio': promedio,
        'letra': letra
    }

def mostrar_reporte(reporte):
    """Muestra reporte formateado"""
    print(f"Estudiante: {reporte['nombre']}")
    print(f"Parcial 1: {reporte['parcial1']}")
    print(f"Parcial 2: {reporte['parcial2']}")
    print(f"Examen Final: {reporte['final']}")
    print(f"Promedio: {reporte['promedio']:.2f}")
    print(f"Letra: {reporte['letra']}")

# Prueba BOTTOM-UP
reporte1 = crear_reporte("Juan", 85, 90, 88)
mostrar_reporte(reporte1)

# ############################################################################
# COMPARACIÓN
# ############################################################################

print("\n" + "=" * 70)
print("COMPARACIÓN DE ESTRATEGIAS")
print("=" * 70)

print("""
TOP-DOWN:
---------
✓ Directo y simple para casos únicos
✓ Fácil de entender al inicio
✓ Menos líneas de código
✗ Difícil de reutilizar partes
✗ Difícil de probar componentes
✗ Menos flexible

BOTTOM-UP:
----------
✓ Altamente reutilizable
✓ Fácil de probar cada función
✓ Muy flexible y modular
✓ Las funciones pueden usarse en otros contextos
✗ Más código inicial
✗ Requiere visión previa del dominio

EJEMPLO DE VENTAJA BOTTOM-UP:
Ahora podemos reutilizar nuestras funciones básicas:

- calcular_nota_ponderada() → Útil para otros cálculos
- asignar_letra_por_nota() → Reutilizable en diferentes contextos
- comparar_rango() → Función genérica para validaciones
""")

# ============================================================================
# DEMOSTRANDO REUTILIZACIÓN BOTTOM-UP
# ============================================================================

print("\n--- DEMOSTRANDO REUTILIZACIÓN BOTTOM-UP ---\n")

# Reutilizar para múltiples estudiantes
estudiantes_datos = [
    ("Ana", 78, 82, 85),
    ("Bob", 95, 92, 98),
    ("Carlos", 65, 72, 68),
]

print("PROCESANDO MÚLTIPLES ESTUDIANTES:\n")

todos_reportes = []
for nombre, p1, p2, final in estudiantes_datos:
    reporte = crear_reporte(nombre, p1, p2, final)
    todos_reportes.append(reporte)
    mostrar_reporte(reporte)
    print()

# Estadísticas generales (reutilizando funciones)
print("--- ESTADÍSTICAS GENERALES ---\n")

suma_promedios = sumar_tres(
    todos_reportes[0]['promedio'],
    todos_reportes[1]['promedio'],
    todos_reportes[2]['promedio']
)

promedio_general = suma_promedios / 3

print(f"Total estudiantes: {len(todos_reportes)}")
print(f"Promedio general: {promedio_general:.2f}")

# Contar A's
a_count = 0
for reporte in todos_reportes:
    if reporte['letra'] == 'A':
        a_count = a_count + 1

print(f"Estudiantes con A: {a_count}")

print("\n" + "=" * 70)
