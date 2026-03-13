"""
SEMANA 11 - EJEMPLO 01: Calculadora de Muros de Block
Sistema completo y funcional para presupuestar muros
"""

print("="*70)
print("CALCULADORA DE MUROS DE BLOCK - SISTEMA COMPLETO")
print("="*70)

import math

# ============================================================================
# NIVEL 1: FUNCIONES GEOMÉTRICAS
# ============================================================================

def area_muro(largo, alto):
    """Calcula área de un muro rectangular."""
    return largo * alto

# ============================================================================
# NIVEL 2: FUNCIONES DE CANTIDADES
# ============================================================================

def bloques_necesarios(area_m2, ancho_block=0.20, alto_block=0.15, desperdicio=0.05):
    """Calcula cantidad de bloques incluyendo porcentaje de desperdicio.
    
    Aplicación: Block estándar de construcción 20cm × 15cm
    """
    area_block = ancho_block * alto_block
    bloques_sin_desperdicio = area_m2 / area_block
    bloques_con_desperdicio = bloques_sin_desperdicio * (1 + desperdicio)
    return int(bloques_con_desperdicio)

def mortero_necesario(area_m2, sacos_por_m2=1/5):
    """Calcula sacos de mortero necesarios.
    
    Estándar: 1 saco per 5 m² de muro
    """
    return math.ceil(area_m2 * sacos_por_m2)

# ============================================================================
# NIVEL 3: FUNCIONES DE COSTO
# ============================================================================

def costo_bloques(area_m2, precio_unitario=8, ancho=0.20, alto=0.15, desperdicio=0.05):
    """Calcula costo total de bloques."""
    n_bloques = bloques_necesarios(area_m2, ancho, alto, desperdicio)
    return n_bloques * precio_unitario

def costo_mortero(area_m2, precio_saco=50):
    """Calcula costo total de mortero."""
    n_sacos = mortero_necesario(area_m2)
    return n_sacos * precio_saco

def costo_muro_completo(largo, alto, precio_block=8, precio_mortero=50):
    """Calcula costo TOTAL del muro (bloques + mortero)."""
    area = area_muro(largo, alto)
    costo_b = costo_bloques(area, precio_block)
    costo_m = costo_mortero(area, precio_mortero)
    
    return {
        "area": area,
        "bloques": bloques_necesarios(area),
        "mortero": mortero_necesario(area),
        "costo_bloques": costo_b,
        "costo_mortero": costo_m,
        "costo_total": costo_b + costo_m,
        "costo_m2": (costo_b + costo_m) / area,
    }

# ============================================================================
# NIVEL 4: FUNCIÓN PRINCIPAL CON REPORTES
# ============================================================================

def reporte_muro(nombre, largo, alto, precio_block=8, precio_mortero=50):
    """Genera reporte profesional de un muro."""
    datos = costo_muro_completo(largo, alto, precio_block, precio_mortero)
    
    print(f"""
╔════════════════════════════════════════════════════╗
║  PRESUPUESTO: {nombre:<30}  ║
╚════════════════════════════════════════════════════╝

ESPECIFICACIONES TÉCNICAS:
  Dimensiones:      {largo} m × {alto} m
  Área:             {datos['area']:.1f} m²

MATERIALES NECESARIOS:
  Bloques:          {datos['bloques']} unidades @ Q{precio_block}/u
  Mortero:          {datos['mortero']} sacos @ Q{precio_mortero}/saco

DESGLOSE DE COSTOS:
  Bloques:          Q {datos['costo_bloques']:>10,.2f}
  Mortero:          Q {datos['costo_mortero']:>10,.2f}
  ─────────────────────────────────────
  COSTO TOTAL:      Q {datos['costo_total']:>10,.2f}

ANÁLISIS UNITARIO:
  Costo por m²:     Q {datos['costo_m2']:>10,.2f}
  Costo per bloque: Q {datos['costo_bloques'] / datos['bloques']:>10,.2f}

════════════════════════════════════════════════════
""")
    
    return datos

# ============================================================================
# USO COMPLETO: MÚLTIPLES MUROS
# ============================================================================

def presupuesto_proyecto(lista_muros):
    """Genera presupuesto de TODOS los muros del proyecto."""
    
    print("\n" + "="*70)
    print("PRESUPUESTO DE PROYECTO - TODOS LOS MUROS")
    print("="*70)
    
    total_bloques = 0
    total_mortero = 0
    total_costo = 0
    
    print(f"\n{'Muro':<20} {'Largo':<8} {'Alto':<8} {'Costo Total':<15} {'Costo/m²':<12}")
    print("-"*70)
    
    for nombre, largo, alto in lista_muros:
        datos = costo_muro_completo(largo, alto)
        total_bloques += datos['bloques']
        total_mortero += datos['mortero']
        total_costo += datos['costo_total']
        
        print(f"{nombre:<20} {largo:<8} {alto:<8} Q {datos['costo_total']:>12,.2f} Q {datos['costo_m2']:>10,.2f}")
    
    print("-"*70)
    print(f"{'TOTAL':<20} {'-':<8} {'-':<8} Q {total_costo:>12,.2f}")
    
    print(f"""
RESUMEN DE MATERIALES TOTALES:
  Bloques:          {total_bloques} unidades
  Mortero:          {total_mortero} sacos
  
PRESUPUESTO GENERAL:
  Inversión total:  Q {total_costo:,.2f}
""")
    
    return total_costo

# ============================================================================
# EJECUCIÓN: EJEMPLO PRÁCTICO
# ============================================================================

if __name__ == "__main__":
    # Caso 1: Un muro individual
    print("\n[CASO 1] Muro Individual")
    reporte_muro("Muro Frontal", 20, 3)
    
    # Caso 2: Proyecto completo (múltiples muros)
    print("\n[CASO 2] Proyecto de Casa Pequeña")
    
    muros_proyecto = [
        ("Muro Frontal", 8, 3),
        ("Muro Lateral Izq", 6, 3),
        ("Muro Lateral Der", 6, 3),
        ("Muro Posterior", 8, 2.5),
    ]
    
    presupuesto_total = presupuesto_proyecto(muros_proyecto)
    
    print("\n" + "="*70)
    print(f"PROYECTO LISTO PARA PRESENTAR AL CLIENTE")
    print(f"Presupuesto Total: Q {presupuesto_total:,.2f}")
    print("="*70)
