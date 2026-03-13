"""
SEMANA 11 - CLASE B: LIVE CODING
Calculadora de Columnas - Presupuesto Completo
"""

print("\n" + "="*70)
print("LIVE CODING - SEMANA 11 CLASE B: CALCULADORA DE COLUMNAS")
print("="*70)

import math

# FUNCIONES BÁSICAS
def volumen_columna(lado_cm, altura_m):
    """Volumen de columna cuadrada."""
    lado_m = lado_cm / 100
    return (lado_m ** 2) * altura_m

def peso_columna(lado_cm, altura_m, densidad=2400):
    """Peso en kg."""
    volumen = volumen_columna(lado_cm, altura_m)
    return volumen * densidad

def costo_columna_concreto(lado_cm, altura_m, precio_m3=1500):
    """Costo de concreto."""
    volumen = volumen_columna(lado_cm, altura_m)
    return volumen * precio_m3

def costo_columna_total(lado_cm, altura_m, precio_m3=1500):
    """Costo total incluyendo acero (aprox)."""
    concreto = costo_columna_concreto(lado_cm, altura_m, precio_m3)
    peso = peso_columna(lado_cm, altura_m)
    acero = (peso * 0.01) * 25  # 1% en acero @ Q25/kg
    return concreto + acero

# GENERAR REPORTE
def reporte_columna(numero, lado_cm, altura_m):
    """Reporte de una columna."""
    vol = volumen_columna(lado_cm, altura_m)
    peso = peso_columna(lado_cm, altura_m)
    costo = costo_columna_total(lado_cm, altura_m)
    
    print(f"Columna {numero}: {lado_cm}cm × {altura_m}m")
    print(f"  Volumen: {vol:.4f} m³")
    print(f"  Peso: {peso:,.0f} kg")
    print(f"  Costo: Q {costo:,.2f}")
    
    return {"volumen": vol, "peso": peso, "costo": costo}

# PRESUPUESTO MÚLTIPLES COLUMNAS
def presupuesto_columnas(lista_columnas):
    """Calcula presupuesto de varias columnas."""
    
    print("\nTABLA: PRESUPUESTO DE COLUMNAS")
    print("="*70)
    print(f"{'#':<3} {'Lado':<8} {'Altura':<8} {'Volumen':<12} {'Peso':<12} {'Costo':<12}")
    print("="*70)
    
    total_volumen = 0
    total_peso = 0
    total_costo = 0
    
    for i, (lado, altura) in enumerate(lista_columnas, 1):
        vol = volumen_columna(lado, altura)
        peso = peso_columna(lado, altura)
        costo = costo_columna_total(lado, altura)
        
        total_volumen += vol
        total_peso += peso
        total_costo += costo
        
        print(f"{i:<3} {lado:<8} {altura:<8.2f} {vol:<12.4f} {peso:<12.0f} Q {costo:<11,.0f}")
    
    print("="*70)
    print(f"{'TOTAL':<30} {total_volumen:<12.4f} {total_peso:<12.0f} Q {total_costo:<11,.0f}")
    print("="*70)
    
    return {
        "volumen_total": total_volumen,
        "peso_total": total_peso,
        "costo_total": total_costo,
        "num_columnas": len(lista_columnas),
    }

# DATOS DEL PROYECTO
columnas = [
    (30, 3.2),  # Lado 30cm, altura 3.2m
    (30, 3.2),
    (30, 3.2),
    (40, 3.5),  # Lado 40cm, altura 3.5m
    (40, 3.5),
    (35, 3.2),  # Lado 35cm, altura 3.2m
    (35, 3.2),
    (30, 3.2),
]

# GENERAR PRESUPUESTO
presupuesto = presupuesto_columnas(columnas)

# RESUMEN
print(f"\nRESUMEN EJECUTIVO:")
print(f"  Total columnas: {presupuesto['num_columnas']}")
print(f"  Concreto total: {presupuesto['volumen_total']:.3f} m³")
print(f"  Peso total: {presupuesto['peso_total']:,.0f} kg ({presupuesto['peso_total']/1000:.1f} T)")
print(f"  Presupuesto: Q {presupuesto['costo_total']:,.2f}")
print(f"  Promedio por columna: Q {presupuesto['costo_total'] / presupuesto['num_columnas']:,.2f}")

print("\n" + "="*70)
