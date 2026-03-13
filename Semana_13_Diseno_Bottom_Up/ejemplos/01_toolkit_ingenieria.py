"""
SEMANA 13 - EJEMPLO 01: Bottom-Up - Toolkit de Ingeniería
Una "caja de herramientas" reutilizable en CUALQUIER proyecto
"""

import math

print("TOOLKIT DE INGENIERÍA CIVIL - BOTTOM-UP DESIGN")
print("=" * 70)

# ============================================================================
# NIVEL 1: FUNCIONES ATÓMICAS - Geometría Básica
# ============================================================================

print("\n[TOOLKIT] Funciones Geométricas Básicas")

def area_rectangulo(base, altura):
    """Área de rectángulo."""
    return base * altura

def area_circulo(radio):
    """Área de círculo."""
    return math.pi * (radio ** 2)

def area_trapecio(base1, base2, altura):
    """Área de trapecio."""
    return ((base1 + base2) / 2) * altura

def volumen_prisma(area_base, altura):
    """Volumen de cualquier prisma."""
    return area_base * altura

def volumen_cilindro(radio, altura):
    """Volumen de cilindro."""
    return area_circulo(radio) * altura

# ============================================================================
# NIVEL 2: FUNCIONES DE PROPIEDADES
# ============================================================================

print("[TOOLKIT] Funciones de Propiedades de Materiales")

def peso_concreto(volumen_m3, densidad=2400):
    """Peso de concreto."""
    return volumen_m3 * densidad

def costo_concreto(volumen_m3, precio_m3=1500):
    """Costo de concreto."""
    return volumen_m3 * precio_m3

def convertir_cm_a_m(centimetros):
    """Convierte cm a metros."""
    return centimetros / 100

# ============================================================================
# USO: Aplicar toolkit a problema específico (presupuesto de casa)
# ============================================================================

print("\n[USO] Aplicar toolkit a presupuesto de casa")
print("-" * 70)

# Datos del proyecto
area_casa = 120  # m²
perimetro = 4 * math.sqrt(area_casa)  # Estimar
num_columnas = 8
lado_columna_cm = 30
altura_columna = 3.2

# USAR EL TOOLKIT
area_cimientos = area_rectangulo(20, 0.8)  # Aproximado
volumen_cimientos = volumen_prisma(area_cimientos, perimetro)
costo_cimientos = costo_concreto(volumen_cimientos)

volumen_columnas = volumen_cilindro(convertir_cm_a_m(lado_columna_cm), altura_columna) * num_columnas
costo_columnas = costo_concreto(volumen_columnas)

costo_total = costo_cimientos + costo_columnas

print(f"Cimientos: Q {costo_cimientos:>10,.2f}")
print(f"Columnas:  Q {costo_columnas:>10,.2f}")
print(f"TOTAL:     Q {costo_total:>10,.2f}")

print(f"\n✓ Usamos {6} funciones del toolkit")
print(f"✓ Código modular y reutilizable")
print(f"✓ El mismo toolkit se usa para CUALQUIER proyecto")

print("\n" + "=" * 70)
