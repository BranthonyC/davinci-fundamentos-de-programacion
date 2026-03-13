# =====================================================
# EJEMPLO 3: Cálculo de Volumen de Columnas
# =====================================================
# Aplicación: Cuánto concreto necesito para las columnas

import math

print("=" * 60)
print("CALCULADOR DE VOLUMEN DE COLUMNAS")
print("=" * 60)

# COLUMNAS CILÍNDRICAS
print("\n1. COLUMNAS CILÍNDRICAS")
print("-" * 60)
print("Fórmula: V = π × r² × h")

# Columna 1: Cilíndrica
diametro_1 = 0.30  # metros
altura_1 = 3.0     # metros
radio_1 = diametro_1 / 2
volumen_cilindrico_1 = math.pi * (radio_1 ** 2) * altura_1
densidad_concreto = 2400  # kg/m³
peso_1 = volumen_cilindrico_1 * densidad_concreto

print(f"\nColumna 1:")
print(f"  Diámetro: {diametro_1} m")
print(f"  Altura: {altura_1} m")
print(f"  Volumen: {volumen_cilindrico_1:.4f} m³")
print(f"  Peso: {peso_1:.2f} kg ({peso_1/1000:.2f} toneladas)")

# Columna 2: Cilíndrica
diametro_2 = 0.35
altura_2 = 3.5
radio_2 = diametro_2 / 2
volumen_cilindrico_2 = math.pi * (radio_2 ** 2) * altura_2
peso_2 = volumen_cilindrico_2 * densidad_concreto

print(f"\nColumna 2:")
print(f"  Diámetro: {diametro_2} m")
print(f"  Altura: {altura_2} m")
print(f"  Volumen: {volumen_cilindrico_2:.4f} m³")
print(f"  Peso: {peso_2:.2f} kg ({peso_2/1000:.2f} toneladas)")

# COLUMNAS RECTANGULARES
print("\n2. COLUMNAS RECTANGULARES")
print("-" * 60)
print("Fórmula: V = ancho × largo × altura")

# Columna 3: Rectangular
ancho_3 = 0.25  # metros
largo_3 = 0.35  # metros
altura_3 = 3.0
volumen_rectangular_3 = ancho_3 * largo_3 * altura_3
peso_3 = volumen_rectangular_3 * densidad_concreto

print(f"\nColumna 3:")
print(f"  Ancho: {ancho_3} m")
print(f"  Largo: {largo_3} m")
print(f"  Altura: {altura_3} m")
print(f"  Volumen: {volumen_rectangular_3:.4f} m³")
print(f"  Peso: {peso_3:.2f} kg ({peso_3/1000:.2f} toneladas)")

# RESUMEN
print("\n" + "=" * 60)
print("RESUMEN TOTAL")
print("=" * 60)

volumen_total = volumen_cilindrico_1 + volumen_cilindrico_2 + volumen_rectangular_3
peso_total = peso_1 + peso_2 + peso_3
costo_por_m3 = 2500  # Quetzales
costo_total = volumen_total * costo_por_m3

print(f"Volumen total de concreto: {volumen_total:.4f} m³")
print(f"Peso total: {peso_total:.2f} kg ({peso_total/1000:.2f} toneladas)")
print(f"Costo (Q {costo_por_m3} por m³): Q {costo_total:,.2f}")

print("=" * 60)

