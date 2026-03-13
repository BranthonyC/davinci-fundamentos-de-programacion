"""
SEMANA 10 - CLASE A: LIVE CODING
Refactorizar código repetido en funciones

Instructor: Comienza con código repetido, refactoriza EN VIVO
Estudiantes: Ven el proceso de transformación
"""

print("\n" + "="*70)
print("LIVE CODING - SEMANA 10 CLASE A: DE REPETICIÓN A FUNCIÓN")
print("="*70)

import math

# ============================================================================
# FASE 1: CÓDIGO SIN FUNCIONES (Mal - Repetido)
# ============================================================================

print("\n[FASE 1] CÓDIGO SIN FUNCIÓN (repetido 5 veces)")
print("-"*70)

# Calcular peso de viga 1
largo1 = 5.0
ancho1 = 0.25
alto1 = 0.40
densidad = 2400

area1 = ancho1 * alto1
volumen1 = area1 * largo1
peso1 = volumen1 * densidad
print(f"Viga 1: {peso1:.1f} kg")

# Calcular peso de viga 2 (REPETICIÓN)
largo2 = 6.0
ancho2 = 0.25
alto2 = 0.40

area2 = ancho2 * alto2
volumen2 = area2 * largo2
peso2 = volumen2 * densidad
print(f"Viga 2: {peso2:.1f} kg")

# Calcular peso de viga 3 (MÁS REPETICIÓN)
largo3 = 7.0
ancho3 = 0.30
alto3 = 0.50

area3 = ancho3 * alto3
volumen3 = area3 * largo3
peso3 = volumen3 * densidad
print(f"Viga 3: {peso3:.1f} kg")

print("\n⚠️  PROBLEMA:")
print("   • Código repetido 3 veces")
print("   • Si hay error en la fórmula, corregir en 3 lugares")
print("   • Si queremos 50 vigas = 50 bloques iguales")
print("   • MUY malo en ingeniería profesional")

# ============================================================================
# FASE 2: CREAR UNA FUNCIÓN
# ============================================================================

print("\n[FASE 2] CREAR FUNCIÓN: peso_viga()")
print("-"*70)

def peso_viga(largo, ancho, alto, densidad=2400):
    """Calcula peso de una viga rectangular.
    
    Args:
        largo: longitud en metros
        ancho: ancho en metros
        alto: altura en metros
        densidad: densidad del material (default: 2400 kg/m³ para concreto)
    
    Returns:
        float: peso en kilogramos
    """
    area_seccion = ancho * alto
    volumen = area_seccion * largo
    peso = volumen * densidad
    return peso

print("✓ Función creada: peso_viga()")
print("  Puedo usarla para CUALQUIER viga")

# ============================================================================
# FASE 3: USAR LA FUNCIÓN
# ============================================================================

print("\n[FASE 3] USAR LA FUNCIÓN (mucho más limpio)")
print("-"*70)

# Ahora calcular peso de TODAS las vigas con la función
vigas = [
    ("Viga 1", 5.0, 0.25, 0.40),
    ("Viga 2", 6.0, 0.25, 0.40),
    ("Viga 3", 7.0, 0.30, 0.50),
    ("Viga 4", 5.5, 0.25, 0.45),
    ("Viga 5", 8.0, 0.35, 0.50),
]

total_peso = 0

for nombre, l, a, a_alto in vigas:
    peso = peso_viga(l, a, a_alto)
    total_peso += peso
    print(f"{nombre}: {peso:>8.1f} kg")

print("-"*70)
print(f"Peso total: {total_peso:>8.1f} kg")

# ============================================================================
# FASE 4: EXTENDER LA FUNCIÓN
# ============================================================================

print("\n[FASE 4] EXTENDER: Agregar más funciones")
print("-"*70)

def volumen_viga(largo, ancho, alto):
    """Calcula volumen de viga rectangular."""
    return (ancho * alto) * largo

def costo_viga(largo, ancho, alto, precio_m3=1500, densidad=2400):
    """Calcula costo de viga de concreto.
    
    Args:
        largo, ancho, alto: en metros
        precio_m3: precio del concreto por m³ (default: Q1500)
        densidad: densidad (default: 2400 kg/m³)
    
    Returns:
        float: costo en quetzales
    """
    volumen = volumen_viga(largo, ancho, alto)
    costo = volumen * precio_m3
    return costo

# ============================================================================
# FASE 5: USAR TODAS LAS FUNCIONES JUNTAS
# ============================================================================

print("\n[FASE 5] ANÁLISIS COMPLETO DE VIGAS")
print("-"*70)

print(f"\n{'Viga':<10} {'Volumen':>10} {'Peso':>10} {'Costo':>12}")
print("-"*47)

total_volumen = 0
total_peso = 0
total_costo = 0

for nombre, l, a, a_alto in vigas:
    vol = volumen_viga(l, a, a_alto)
    peso = peso_viga(l, a, a_alto)
    costo = costo_viga(l, a, a_alto)
    
    total_volumen += vol
    total_peso += peso
    total_costo += costo
    
    print(f"{nombre:<10} {vol:>8.2f} m³ {peso:>8.1f} kg Q {costo:>9,.2f}")

print("-"*47)
print(f"{'TOTAL':<10} {total_volumen:>8.2f} m³ {total_peso:>8.1f} kg Q {total_costo:>9,.2f}")

# ============================================================================
# RESUMEN FINAL
# ============================================================================

print("\n[RESUMEN]")
print("="*70)

print("""
TRANSFORMACIÓN:

ANTES:  Código repetido → Difícil de mantener
AHORA:  Función reutilizable → Profesional y elegante

FUNCIONES CREADAS:
  • peso_viga(largo, ancho, alto, densidad)
  • volumen_viga(largo, ancho, alto)
  • costo_viga(largo, ancho, alto, precio_m3, densidad)

VENTAJAS:
  ✓ Código limpio
  ✓ Fácil de mantener
  ✓ Reutilizable en otros proyectos
  ✓ Profesional
  ✓ Escalable (100 vigas = 1 loop)

PRÓXIMO PASO:
  Crear una BIBLIOTECA de funciones civiles
""")

print("="*70)
