"""
SEMANA 10 - EJEMPLO 01: De Cálculo Repetido a Función

Caso real: Calcular volumen de columnas
Problema: Mismo cálculo para múltiples columnas
Solución: Una función reutilizable
"""

import math

print("\n" + "="*70)
print("EJEMPLO 01: De Repetición a Función - Volumen de Columnas")
print("="*70)

# ==============================================================================
# ANTES: SIN FUNCIÓN (Mal)
# ==============================================================================

print("\n[ANTES] SIN FUNCIÓN - Código Repetido")
print("-"*70)

# Columna 1: 30cm × 30cm × 3.2m
base1_cm = 30
altura1_m = 3.2
volumen1 = (base1_cm/100) ** 2 * altura1_m
print(f"Columna 1 (30×30×3.2m): {volumen1:.4f} m³")

# Columna 2: 40cm × 40cm × 3.5m
base2_cm = 40
altura2_m = 3.5
volumen2 = (base2_cm/100) ** 2 * altura2_m
print(f"Columna 2 (40×40×3.5m): {volumen2:.4f} m³")

# Columna 3: 35cm × 35cm × 3.2m
base3_cm = 35
altura3_m = 3.2
volumen3 = (base3_cm/100) ** 2 * altura3_m
print(f"Columna 3 (35×35×3.2m): {volumen3:.4f} m³")

print("\n⚠️  PROBLEMAS:")
print("   • Fórmula repetida 3 veces")
print("   • Si hay error, corregir en 3 lugares")
print("   • Código difícil de leer")
print("   • Para 100 columnas = 100 bloques iguales")

# ==============================================================================
# AHORA: CON FUNCIÓN (Bien)
# ==============================================================================

print("\n[AHORA] CON FUNCIÓN - Código Limpio")
print("-"*70)

def volumen_columna(base_cm, altura_m):
    """Calcula volumen de columna cuadrada de concreto.
    
    Fórmula: V = (base/100)² × altura
    
    Args:
        base_cm: lado de la base en centímetros
        altura_m: altura en metros
    
    Returns:
        float: volumen en metros cúbicos
    
    Aplicación civil:
        - Calcular cantidad de concreto necesario
        - Determinar peso de columna
        - Estimar costos
    """
    base_m = base_cm / 100
    volumen = (base_m ** 2) * altura_m
    return volumen

# Ahora usarla para todas las columnas
print("\nUsando función volumen_columna():")

columnas = [
    (30, 3.2, "Columna 1"),
    (40, 3.5, "Columna 2"),
    (35, 3.2, "Columna 3"),
    (30, 3.2, "Columna 4"),
    (40, 3.5, "Columna 5"),
]

total_volumen = 0

for base, altura, nombre in columnas:
    vol = volumen_columna(base, altura)
    total_volumen += vol
    print(f"{nombre} ({base}cm × {altura}m): {vol:.4f} m³")

print("-"*70)
print(f"Volumen total: {total_volumen:.4f} m³")

# ==============================================================================
# EXTENDER: AGREGAR MÁS FUNCIONES
# ==============================================================================

print("\n[EXTENDER] USAR FUNCIÓN EN OTROS CÁLCULOS")
print("-"*70)

def peso_columna(base_cm, altura_m, densidad=2400):
    """Calcula peso de columna de concreto.
    
    Args:
        base_cm: lado de base en cm
        altura_m: altura en m
        densidad: densidad del concreto (default: 2400 kg/m³)
    
    Returns:
        float: peso en kilogramos
    """
    volumen = volumen_columna(base_cm, altura_m)  # ← Reutiliza función anterior
    peso = volumen * densidad
    return peso

def costo_columna(base_cm, altura_m, precio_m3=1500):
    """Calcula costo de columna de concreto.
    
    Args:
        base_cm: lado de base en cm
        altura_m: altura en m
        precio_m3: precio del concreto (default: Q1500/m³)
    
    Returns:
        float: costo en quetzales
    """
    volumen = volumen_columna(base_cm, altura_m)  # ← Reutiliza función anterior
    costo = volumen * precio_m3
    return costo

# Ahora generar un reporte completo

print("\nREPORTE DETALLADO DE COLUMNAS")
print("-"*70)
print(f"{'Columna':<12} {'Volumen':>12} {'Peso':>12} {'Costo':>12}")
print("-"*70)

costo_total = 0

for base, altura, nombre in columnas:
    vol = volumen_columna(base, altura)
    peso = peso_columna(base, altura)
    costo = costo_columna(base, altura)
    costo_total += costo
    
    print(f"{nombre:<12} {vol:>10.4f} m³ {peso:>10.0f} kg Q {costo:>10,.2f}")

print("-"*70)
print(f"{'TOTAL':<12} {total_volumen:>10.4f} m³ {peso_columna(40,3.5)*5:>10.0f} kg Q {costo_total:>10,.2f}")

# ==============================================================================
# VENTAJAS FINALES
# ==============================================================================

print("\n[COMPARACIÓN]")
print("="*70)

comparacion = """
SIN FUNCIÓN:
  • 15 líneas de código
  • Repetición visible
  • Difícil de mantener
  • Propenso a errores

CON FUNCIÓN:
  • 5 líneas para usar
  • Código limpio
  • Fácil de mantener
  • Profesional
  • Reutilizable en otros proyectos
  
REGLA DE ORO:
"Si escribes el mismo código 2 veces, crea una función."

AHORA:
→ Ya sabes hacer funciones
→ Próximo: Biblioteca completa de funciones civiles
→ Luego: Sistemas grandes basados en funciones
"""

print(comparacion)
print("="*70)
