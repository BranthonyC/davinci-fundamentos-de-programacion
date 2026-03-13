# ====================================
# LIVE CODING - CLASE B: Presupuesto
# ====================================

print("=== PRESUPUESTO DE LOSA ===\n")

print("PASO 1: INPUT")
area = float(input("Área (m²): "))
espesor = float(input("Espesor (cm): ")) / 100

print("\nPASO 2: PROCESS")
volumen = area * espesor
concreto_kg = volumen * 2400
acero_kg = area * 15
costo_concreto = concreto_kg * 5
costo_acero = acero_kg * 20
costo_labor = area * 200
total = costo_concreto + costo_acero + costo_labor

print("\nPASO 3: OUTPUT")
print(f"\n--- MATERIALES ---")
print(f"Concreto: {concreto_kg:,.0f} kg")
print(f"Acero: {acero_kg:,.0f} kg")
print(f"\n--- COSTOS ---")
print(f"Concreto: Q {costo_concreto:,.2f}")
print(f"Acero: Q {costo_acero:,.2f}")
print(f"Mano obra: Q {costo_labor:,.2f}")
print(f"TOTAL: Q {total:,.2f}")

