"""
SEMANA 11 - CLASE A: LIVE CODING
Construir calculadora de muros paso a paso
"""

print("\n" + "="*70)
print("LIVE CODING - SEMANA 11: CALCULADORA DE MUROS")
print("="*70)

# PASO 1: Función básica - Área
def area_muro(largo, alto):
    """Calcula área del muro."""
    return largo * alto

print("\n[PASO 1] Función area_muro()")
area = area_muro(20, 3)
print(f"Área: {area} m²")

# PASO 2: Calcular bloques necesarios
def bloques_necesarios(area, ancho_block=0.20, alto_block=0.15, desperdicio=0.05):
    """Calcula cantidad de bloques incluyendo desperdicio."""
    bloques_perfectos = area / (ancho_block * alto_block)
    total = bloques_perfectos * (1 + desperdicio)
    return int(total)

print("\n[PASO 2] Función bloques_necesarios()")
n_bloques = bloques_necesarios(area)
print(f"Bloques necesarios: {n_bloques} unidades")

# PASO 3: Calcular mortero
def mortero_necesario(area, sacos_por_m2=1/5):
    """Sacos de mortero necesarios."""
    return area * sacos_por_m2

print("\n[PASO 3] Función mortero_necesario()")
n_mortero = mortero_necesario(area)
print(f"Mortero: {n_mortero:.0f} sacos")

# PASO 4: Calcular costos
def costo_muro(largo, alto, precio_block=8, precio_mortero=50):
    """Calcula costo completo del muro."""
    area = area_muro(largo, alto)
    bloques = bloques_necesarios(area)
    mortero = mortero_necesario(area)
    
    costo_bloques = bloques * precio_block
    costo_mortero = mortero * precio_mortero
    costo_total = costo_bloques + costo_mortero
    
    return {
        "area": area,
        "bloques": bloques,
        "mortero": mortero,
        "costo_bloques": costo_bloques,
        "costo_mortero": costo_mortero,
        "costo_total": costo_total,
        "costo_m2": costo_total / area,
    }

print("\n[PASO 4] Función costo_muro() - COMPLETA")
resultado = costo_muro(20, 3)
print(f"Costo total: Q {resultado['costo_total']:,.0f}")

# PASO 5: Generar reporte profesional
def reporte_muro(largo, alto):
    """Genera reporte completo."""
    datos = costo_muro(largo, alto)
    
    print(f"""
╔════════════════════════════════════════════════════╗
║          PRESUPUESTO: MURO DE BLOCK               ║
╚════════════════════════════════════════════════════╝

ESPECIFICACIONES:
  Largo: {largo} m
  Alto:  {alto} m
  Área:  {datos['area']:.1f} m²

MATERIALES:
  Bloques: {datos['bloques']} unidades × Q8 = Q {datos['costo_bloques']:>8,.0f}
  Mortero: {datos['mortero']:.0f} sacos × Q50 = Q {datos['costo_mortero']:>8,.0f}

RESUMEN:
  Costo Total:      Q {datos['costo_total']:>8,.0f}
  Costo por m²:     Q {datos['costo_m2']:>8,.0f}

════════════════════════════════════════════════════
""")

print("\n[PASO 5] Reporte Profesional:")
reporte_muro(20, 3)

# PASO 6: Múltiples muros
def presupuesto_multiples_muros(lista_muros):
    """Calcula presupuesto de múltiples muros."""
    total = 0
    
    print("\n[PASO 6] Presupuesto Múltiples Muros:")
    print("-"*50)
    
    for nombre, largo, alto in lista_muros:
        datos = costo_muro(largo, alto)
        total += datos['costo_total']
        print(f"{nombre:<15} {largo}m × {alto}m = Q {datos['costo_total']:>8,.0f}")
    
    print("-"*50)
    print(f"{'TOTAL':<15} {'':15} Q {total:>8,.0f}")
    
    return total

muros = [
    ("Muro Principal", 20, 3),
    ("Muro Lateral 1", 15, 3),
    ("Muro Lateral 2", 15, 3),
]

presupuesto_multiples_muros(muros)

print("\n" + "="*70)
