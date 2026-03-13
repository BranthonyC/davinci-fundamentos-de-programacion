"""
SEMANA 12 - EJEMPLO 01: Top-Down - Presupuesto de Casa
Muestra cómo planificar ANTES de implementar
"""

import math

# NIVEL 3: Funciones básicas
def area_rectangulo(base, altura):
    return base * altura

def volumen_cilindro(radio, altura):
    return math.pi * (radio ** 2) * altura

def volumen_concreto(volumen_m3, densidad=2400):
    return volumen_m3 * densidad

# NIVEL 2: Funciones de partidas
def costo_cimientos(perimetro, profundidad=0.8, ancho=0.4, precio_m3=1500):
    volumen = perimetro * profundidad * ancho
    return volumen * precio_m3

def costo_columnas(numero, radio, altura, precio_m3=1500):
    volumen = volumen_cilindro(radio, altura) * numero
    return volumen * precio_m3

def costo_losas(area_m2, num_losas, espesor=0.15, precio_m3=1500):
    volumen = area_m2 * num_losas * espesor
    return volumen * precio_m3

# NIVEL 1: Función principal
def presupuesto_casa(area_m2, num_pisos, precio_m3=1500):
    """
    Calcula presupuesto TOTAL de casa siguiendo Top-Down.
    
    Args:
        area_m2: área total en m²
        num_pisos: número de pisos
        precio_m3: precio del concreto
    
    Returns:
        dict con desglose completo
    """
    
    # Estimar dimensiones
    perimetro = 4 * math.sqrt(area_m2)
    altura_total = num_pisos * 3.2
    
    # Calcular cada partida
    cim = costo_cimientos(perimetro, precio_m3=precio_m3)
    col = costo_columnas(8, 0.25, altura_total, precio_m3=precio_m3)
    losas = costo_losas(area_m2, num_pisos, precio_m3=precio_m3)
    
    # Total
    total = cim + col + losas
    
    return {
        "cimientos": cim,
        "columnas": col,
        "losas": losas,
        "total": total,
        "costo_m2": total / area_m2,
    }

# USO
if __name__ == "__main__":
    print("PRESUPUESTO DE CASA - TOP-DOWN DESIGN")
    print("=" * 60)
    
    resultado = presupuesto_casa(120, 2)
    
    print(f"Cimientos:  Q {resultado['cimientos']:>10,.2f}")
    print(f"Columnas:   Q {resultado['columnas']:>10,.2f}")
    print(f"Losas:      Q {resultado['losas']:>10,.2f}")
    print("-" * 60)
    print(f"TOTAL:      Q {resultado['total']:>10,.2f}")
    print(f"Costo/m²:   Q {resultado['costo_m2']:>10,.2f}")
