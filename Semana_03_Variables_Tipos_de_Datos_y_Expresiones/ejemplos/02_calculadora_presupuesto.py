# ================================================
# EJEMPLO 2: Calculadora de Presupuesto
# ================================================

print("=" * 70)
print("CALCULADORA DE PRESUPUESTO INTERACTIVO")
print("=" * 70)

# Entrada de datos
print("\nIngresa los datos del proyecto:")
area = float(input("  Área total (m²): "))
costo_m2 = float(input("  Costo por m² (Q): "))
porcentaje_overhead = float(input("  Porcentaje de overhead (%): "))

# Cálculos
subtotal = area * costo_m2
overhead = subtotal * (porcentaje_overhead / 100)
total = subtotal + overhead

# Desglose (estimados típicos)
estructuras = subtotal * 0.35
acabados = subtotal * 0.30
instalaciones = subtotal * 0.20
otros = subtotal * 0.15

# Reporte
print("\n" + "=" * 70)
print("PRESUPUESTO DETALLADO")
print("=" * 70)

print(f"\nDatos de entrada:")
print(f"  Área: {area:>20,.2f} m²")
print(f"  Costo/m²: {costo_m2:>20,.2f} Q")
print(f"  Overhead: {porcentaje_overhead:>20,.1f}%")

print(f"\n--- SUBTOTAL ---")
print(f"  Subtotal: {subtotal:>20,.2f} Q")

print(f"\n--- DESGLOSE POR PARTIDA ---")
print(f"  Estructuras (35%): {estructuras:>20,.2f} Q")
print(f"  Acabados (30%): {acabados:>20,.2f} Q")
print(f"  Instalaciones (20%): {instalaciones:>20,.2f} Q")
print(f"  Otros (15%): {otros:>20,.2f} Q")
print(f"  {'─' * 50}")
print(f"  Total partidas: {estructuras + acabados + instalaciones + otros:>20,.2f} Q")

print(f"\n--- ADMINISTRACIÓN Y CONTINGENCIA ---")
print(f"  Overhead ({porcentaje_overhead}%): {overhead:>20,.2f} Q")

print(f"\n{'=' * 70}")
print(f"  COSTO TOTAL: {total:>20,.2f} Q")
print(f"{'=' * 70}")

# Información adicional
costo_m2_con_overhead = total / area
incremento_porcentaje = (overhead / subtotal) * 100

print(f"\n--- INFORMACIÓN ADICIONAL ---")
print(f"  Costo/m² (con overhead): Q {costo_m2_con_overhead:,.2f}/m²")
print(f"  Incremento real: {incremento_porcentaje:.1f}%")

