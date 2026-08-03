# ============================================================
# EJEMPLO RESUELTO — Problema de Mediana Escala
# Análisis de sección transversal rectangular de concreto
# ============================================================
# DISEÑO TOP-DOWN:
#   main()
#   ├── pedir_dimensiones()     → (base, altura)
#   ├── pedir_carga()           → carga en kN
#   ├── calcular_area()         → área en cm²
#   ├── calcular_peso()         → peso en kg
#   ├── verificar_capacidad()   → True / False
#   └── mostrar_reporte()       → imprime resultados
# ============================================================

DENSIDAD_CONCRETO = 2400  # kg/m³


def pedir_dimensiones():
    """Solicita base y altura de la sección al usuario."""
    print("--- Dimensiones de la sección ---")
    base = float(input("Base (cm): "))
    altura = float(input("Altura (cm): "))
    return base, altura


def pedir_carga():
    """Solicita la carga axial aplicada sobre la columna."""
    print("\n--- Carga aplicada ---")
    carga = float(input("Carga (kN): "))
    return carga


def calcular_area(base, altura):
    """Calcula el área de la sección transversal en cm²."""
    return base * altura


def calcular_peso(base, altura, longitud_m=1.0):
    """
    Estima el peso propio de la columna en kg.
    Asume longitud de 1 metro por defecto.
    Convierte cm → m antes de calcular.
    """
    volumen_m3 = (base / 100) * (altura / 100) * longitud_m
    return volumen_m3 * DENSIDAD_CONCRETO


def verificar_capacidad(area_cm2, carga_kn):
    """
    Verifica si la sección puede resistir la carga.
    Criterio simplificado: área mínima = 10 cm² por kN aplicado.
    Retorna True si la sección es adecuada, False si no lo es.
    """
    area_minima_requerida = carga_kn * 10
    return area_cm2 >= area_minima_requerida


def mostrar_reporte(base, altura, area, peso, carga, es_adecuada):
    """Imprime el reporte final con todos los resultados."""
    print("\n" + "=" * 40)
    print("       REPORTE DE SECCIÓN")
    print("=" * 40)
    print(f"  Dimensiones    : {base} cm × {altura} cm")
    print(f"  Área sección   : {area:.2f} cm²")
    print(f"  Peso propio    : {peso:.1f} kg")
    print(f"  Carga aplicada : {carga} kN")
    print("-" * 40)

    if es_adecuada:
        print("  RESULTADO: SECCIÓN ADECUADA ✓")
    else:
        area_requerida = carga * 10
        print("  RESULTADO: SECCIÓN INSUFICIENTE ✗")
        print(f"  Se requieren al menos {area_requerida:.0f} cm²")

    print("=" * 40)


def main():
    """Orquesta el flujo completo del análisis."""
    print("ANALIZADOR DE SECCIÓN TRANSVERSAL\n")

    base, altura = pedir_dimensiones()
    carga = pedir_carga()

    area = calcular_area(base, altura)
    peso = calcular_peso(base, altura)
    es_adecuada = verificar_capacidad(area, carga)

    mostrar_reporte(base, altura, area, peso, carga, es_adecuada)


main()
