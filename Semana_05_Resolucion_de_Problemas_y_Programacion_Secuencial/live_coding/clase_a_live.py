# ====================================
# LIVE CODING - CLASE A: Excavación
# ====================================

print("Paso 1: INPUT - Obtener datos")
ancho = float(input("Ancho (m): "))
largo = float(input("Largo (m): "))
profundidad = float(input("Profundidad (m): "))

print("\nPaso 2: PROCESS - Calcular")
espacio = 0.5
ancho_total = ancho + (2 * espacio)
largo_total = largo + (2 * espacio)
volumen = ancho_total * largo_total * profundidad
peso_suelo = volumen * 1800

print("\nPaso 3: OUTPUT - Mostrar")
print(f"\nVolumen de excavación: {volumen:.2f} m³")
print(f"Peso de suelo: {peso_suelo:,.0f} kg ({peso_suelo/1000:,.0f} ton)")

