"""
SEMANA 14 - EJEMPLO 01: Análisis del Sistema de Estimador
Muestra la estructura de datos y funciones necesarias
"""

import math

print("\n" + "=" * 70)
print("ESTIMADOR DE COSTOS - ANÁLISIS DEL SISTEMA")
print("=" * 70)

# ============================================================================
# ESTRUCTURA DE DATOS DEL PROYECTO
# ============================================================================

print("\n[DATOS] Estructura de Proyecto")

proyecto = {
    "nombre": "Casa en Guatemala",
    "area_m2": 120,
    "num_pisos": 2,
    "zona_sismica": 2,
    "acabado": 2,  # 1=económico, 2=medio, 3=premium
}

# Precios unitarios (mercado Guatemala 2026)
precios = {
    "concreto_m3": 1500,
    "acero_kg": 25,
    "block_m2": 80,
    "mortero_saco": 50,
    "pintura_m2": 25,
    "azulejo_m2": 150,
    "electricidad_m2": 30,
    "plomeria_m2": 40,
}

print(f"Proyecto: {proyecto['nombre']}")
print(f"  Área: {proyecto['area_m2']} m²")
print(f"  Pisos: {proyecto['num_pisos']}")
print(f"  Acabado: {'económico' if proyecto['acabado']==1 else 'medio' if proyecto['acabado']==2 else 'premium'}")

# ============================================================================
# FUNCIONES BASE (NIVEL 3)
# ============================================================================

print("\n[FUNCIONES] Nivel 3 - Geométricas Básicas")

def perimetro_estimado(area_m2):
    return 4 * math.sqrt(area_m2)

def altura_total(num_pisos, altura_piso=3.2):
    return num_pisos * altura_piso

def volumen_cimientos(perimetro, profundidad=0.8, ancho=0.4):
    return perimetro * profundidad * ancho

def area_paredes(perimetro, altura):
    return perimetro * altura

# Pruebas
perim = perimetro_estimado(proyecto['area_m2'])
altura_tot = altura_total(proyecto['num_pisos'])
vol_cim = volumen_cimientos(perim)
area_par = area_paredes(perim, altura_tot)

print(f"Perímetro: {perim:.2f} m")
print(f"Altura total: {altura_tot:.2f} m")
print(f"Volumen cimientos: {vol_cim:.4f} m³")
print(f"Área paredes: {area_par:.2f} m²")

# ============================================================================
# FUNCIONES DE PARTIDAS (NIVEL 2)
# ============================================================================

print("\n[FUNCIONES] Nivel 2 - Partidas de Obra")

def costo_cimientos(perimetro, precio_m3=1500):
    volumen = volumen_cimientos(perimetro)
    return volumen * precio_m3

def costo_columnas(num_pisos, area_m2, precio_m3=1500):
    # Aproximado: 8 columnas, 30×30 cm, altura por piso
    num_columnas = 8
    lado = 0.30
    altura = altura_total(num_pisos)
    volumen = (lado ** 2) * altura * num_columnas
    return volumen * precio_m3

def costo_paredes(perimetro, num_pisos, precio_block=80, precio_mortero=50):
    altura = altura_total(num_pisos)
    area = area_paredes(perimetro, altura)
    bloques = int((area / (0.20 * 0.15)) * 1.05)
    sacos_mortero = int(area / 5)
    return (bloques * precio_block) + (sacos_mortero * precio_mortero)

# Pruebas
costo_cim = costo_cimientos(perim, precios['concreto_m3'])
costo_col = costo_columnas(proyecto['num_pisos'], proyecto['area_m2'], precios['concreto_m3'])
costo_par = costo_paredes(perim, proyecto['num_pisos'], precios['block_m2'], precios['mortero_saco'])

print(f"Cimiento: Q {costo_cim:>10,.2f}")
print(f"Columnas: Q {costo_col:>10,.2f}")
print(f"Paredes:  Q {costo_par:>10,.2f}")
print(f"Subtotal: Q {costo_cim + costo_col + costo_par:>10,.2f}")

print("\n" + "=" * 70)
print("Este es el ANÁLISIS que guía la IMPLEMENTACIÓN")
print("Próxima semana: Completar todas las partidas")
print("=" * 70)
