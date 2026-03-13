"""
SEMANA 10 - CLASE B: LIVE CODING
Construir una biblioteca profesional de funciones civiles

Instructor: Construir sistema de funciones EN VIVO
Estudiantes: Ver cómo se arman sistemas complejos
"""

print("\n" + "="*70)
print("LIVE CODING - SEMANA 10 CLASE B: BIBLIOTECA DE INGENIERÍA")
print("="*70)

import math

# ============================================================================
# NIVEL 1: FUNCIONES GEOMÉTRICAS BÁSICAS
# ============================================================================

print("\n[NIVEL 1] FUNCIONES GEOMÉTRICAS BÁSICAS")
print("-"*70)

def area_rectangulo(base, altura):
    """Área de rectángulo."""
    return base * altura

def area_circulo(radio):
    """Área de círculo."""
    return math.pi * (radio ** 2)

def area_trapecio(base1, base2, altura):
    """Área de trapecio."""
    return ((base1 + base2) / 2) * altura

print("✓ area_rectangulo(base, altura)")
print("✓ area_circulo(radio)")
print("✓ area_trapecio(b1, b2, altura)")

# ============================================================================
# NIVEL 2: FUNCIONES DE VOLUMEN
# ============================================================================

print("\n[NIVEL 2] FUNCIONES DE VOLUMEN (usan NIVEL 1)")
print("-"*70)

def volumen_losa(largo, ancho, espesor):
    """Volumen de losa rectangular."""
    area = area_rectangulo(largo, ancho)
    return area * espesor

def volumen_cilindro(radio, altura):
    """Volumen de cilindro."""
    area = area_circulo(radio)
    return area * altura

def volumen_prisma(area_base, altura):
    """Volumen de cualquier prisma."""
    return area_base * altura

print("✓ volumen_losa(largo, ancho, espesor)")
print("  → Internamente usa: area_rectangulo()")
print("✓ volumen_cilindro(radio, altura)")
print("  → Internamente usa: area_circulo()")
print("✓ volumen_prisma(area_base, altura)")

# ============================================================================
# NIVEL 3: FUNCIONES DE PESO Y COSTO
# ============================================================================

print("\n[NIVEL 3] FUNCIONES DE PESO Y COSTO (usan NIVEL 2)")
print("-"*70)

def peso_concreto(volumen_m3, densidad=2400):
    """Peso de concreto."""
    return volumen_m3 * densidad

def peso_losa(largo, ancho, espesor, densidad=2400):
    """Peso total de losa."""
    vol = volumen_losa(largo, ancho, espesor)
    return peso_concreto(vol, densidad)

def costo_concreto(volumen_m3, precio_m3=1500):
    """Costo de concreto."""
    return volumen_m3 * precio_m3

def costo_losa(largo, ancho, espesor, precio_m3=1500):
    """Costo total de losa."""
    vol = volumen_losa(largo, ancho, espesor)
    return costo_concreto(vol, precio_m3)

print("✓ peso_concreto(volumen_m3, densidad)")
print("✓ peso_losa(largo, ancho, espesor, densidad)")
print("  → Internamente usa: volumen_losa() → area_rectangulo()")
print("✓ costo_concreto(volumen_m3, precio_m3)")
print("✓ costo_losa(largo, ancho, espesor, precio_m3)")

# ============================================================================
# NIVEL 4: FUNCIONES DE ESPECIFICACIÓN Y CONTROL DE CALIDAD
# ============================================================================

print("\n[NIVEL 4] CONTROL DE CALIDAD")
print("-"*70)

def resistencia_cumple(fc_obtenido, fc_especificado=210):
    """Verifica si f'c cumple."""
    return fc_obtenido >= fc_especificado

def reportar_losa(numero, largo, ancho, espesor, fc_obtenido, precio_m3=1500):
    """Reporte completo de una losa."""
    
    # Usar funciones de NIVEL 2 y 3
    volumen = volumen_losa(largo, ancho, espesor)
    peso = peso_losa(largo, ancho, espesor)
    costo = costo_losa(largo, ancho, espesor, precio_m3)
    
    # Usar función de NIVEL 4
    cumple = resistencia_cumple(fc_obtenido)
    
    return {
        "numero": numero,
        "volumen": volumen,
        "peso": peso,
        "costo": costo,
        "cumple": cumple,
        "fc": fc_obtenido,
    }

print("✓ resistencia_cumple(fc_obtenido, fc_especificado)")
print("✓ reportar_losa(...)")
print("  → Usa: volumen_losa(), peso_losa(), costo_losa(), resistencia_cumple()")

# ============================================================================
# NIVEL 5: SISTEMA COMPLETO
# ============================================================================

print("\n[NIVEL 5] SISTEMA COMPLETO - PRESUPUESTO DE ESTRUCTURA")
print("-"*70)

def presupuesto_estructura(losas_spec, cilindros_spec, precio_concreto=1500):
    """Calcula presupuesto total de estructura.
    
    Args:
        losas_spec: lista de (largo, ancho, espesor)
        cilindros_spec: lista de (radio, altura)
        precio_concreto: precio por m³
    
    Returns:
        dict con desglose completo
    """
    
    costo_total_losas = 0
    costo_total_cilindros = 0
    
    # Procesar losas
    for largo, ancho, espesor in losas_spec:
        costo_total_losas += costo_losa(largo, ancho, espesor, precio_concreto)
    
    # Procesar cilindros
    for radio, altura in cilindros_spec:
        vol = volumen_cilindro(radio, altura)
        costo_total_cilindros += costo_concreto(vol, precio_concreto)
    
    costo_total = costo_total_losas + costo_total_cilindros
    
    return {
        "losas": costo_total_losas,
        "cilindros": costo_total_cilindros,
        "total": costo_total,
    }

print("✓ presupuesto_estructura(...)")
print("  → Usa TODAS las funciones anteriores")

# ============================================================================
# DEMOSTRACIÓN: USAR TODAS LAS FUNCIONES
# ============================================================================

print("\n[DEMOSTRACIÓN] USAR EL SISTEMA COMPLETO")
print("="*70)

# Especificaciones del proyecto
losas = [
    (10.0, 8.0, 0.15),  # Losa principal
    (6.0, 5.0, 0.12),   # Losa secundaria
]

cilindros = [
    (0.25, 3.2),   # 8 columnas (analizamos 1 aquí)
]

# Calcular presupuesto
presupuesto = presupuesto_estructura(losas, cilindros, 1500)

print(f"\nPRESUPUESTO DE ESTRUCTURA")
print("-"*70)
print(f"Costo losas:      Q {presupuesto['losas']:>12,.2f}")
print(f"Costo cilindros:  Q {presupuesto['cilindros']:>12,.2f}")
print(f"{'─'*70}")
print(f"COSTO TOTAL:      Q {presupuesto['total']:>12,.2f}")

# ============================================================================
# RESUMEN: JERARQUÍA DE FUNCIONES
# ============================================================================

print("\n[JERARQUÍA]")
print("="*70)

jerarquia = """
NIVEL 5: presupuesto_estructura()
         ├─ NIVEL 3: costo_losa() × 2
         │           ├─ NIVEL 2: volumen_losa()
         │           │           ├─ NIVEL 1: area_rectangulo()
         │           │           └─ NIVEL 3: costo_concreto()
         │           └─ NIVEL 2: volumen_losa()
         │
         └─ NIVEL 2: volumen_cilindro()
                     ├─ NIVEL 1: area_circulo()
                     └─ NIVEL 3: costo_concreto()

BENEFICIOS:
✓ Código modular (cada función tiene UN responsabilidad)
✓ Reutilizable (cada función se usa en múltiples lugares)
✓ Mantenible (cambio de fórmula = cambio en 1 lugar)
✓ Testeable (puedo probar cada función por separado)
✓ Escalable (agregar más losas = agregar a lista)
✓ Profesional (así se hace en ingeniería real)
"""

print(jerarquia)
print("="*70)
