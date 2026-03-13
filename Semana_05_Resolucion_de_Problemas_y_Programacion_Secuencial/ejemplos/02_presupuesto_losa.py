# ================================================
# EJEMPLO 2: Presupuesto Completo de Losa
# ================================================

print("=" * 70)
print("PRESUPUESTO DETALLADO - LOSA DE CONCRETO")
print("=" * 70)

# INPUT
print("\nIngresa especificaciones de la losa:")
largo = float(input("  Largo (m): "))
ancho = float(input("  Ancho (m): "))
espesor_cm = float(input("  Espesor (cm): "))

# Convertir
espesor = espesor_cm / 100

# PROCESS - Cálculos básicos
area = largo * ancho
volumen = area * espesor

# Materiales
concreto_kg = volumen * 2400
acero_kg = area * 15  # 15 kg/m² típico
sacos_cemento = concreto_kg / 42.5

# Costos
costo_concreto = concreto_kg * 5  # Q 5/kg
costo_acero = acero_kg * 20  # Q 20/kg
costo_labor = area * 200  # Q 200/m²
costo_materiales = costo_concreto + costo_acero
subtotal = costo_materiales + costo_labor
iva = subtotal * 0.12
total = subtotal + iva

# OUTPUT
print("\n" + "=" * 70)
print("ESPECIFICACIONES")
print("=" * 70)
print(f"Dimensiones: {largo:.2f} × {ancho:.2f} × {espesor_cm:.0f} cm")
print(f"Área: {area:.2f} m²")
print(f"Volumen: {volumen:.2f} m³")

print("\n" + "-" * 70)
print("MATERIALES")
print("-" * 70)
print(f"Concreto: {concreto_kg:>20,.0f} kg")
print(f"Cemento: {sacos_cemento:>20,.0f} sacos")
print(f"Acero: {acero_kg:>20,.0f} kg")

print("\n" + "-" * 70)
print("COSTOS (en Quetzales)")
print("-" * 70)
print(f"Materiales de concreto: {costo_concreto:>15,.2f} Q")
print(f"Acero de refuerzo: {costo_acero:>15,.2f} Q")
print(f"Mano de obra: {costo_labor:>15,.2f} Q")
print(f"Subtotal: {subtotal:>15,.2f} Q")
print(f"IVA (12%): {iva:>15,.2f} Q")
print("-" * 70)
print(f"TOTAL: {total:>15,.2f} Q")
print("=" * 70)

# Información adicional
print(f"\nCosto por m²: Q {total/area:,.2f}/m²")

