# ================================================
# EJEMPLO 1: Cálculo de Volumen de Excavación
# ================================================

print("=" * 70)
print("CÁLCULO DE VOLUMEN DE EXCAVACIÓN")
print("=" * 70)

# INPUT
print("\nIngresa dimensiones de la excavación:")
ancho = float(input("  Ancho (m): "))
largo = float(input("  Largo (m): "))
profundidad = float(input("  Profundidad (m): "))

# PROCESS
espacio_trabajo = 0.5
ancho_excavacion = ancho + (2 * espacio_trabajo)
largo_excavacion = largo + (2 * espacio_trabajo)
volumen = ancho_excavacion * largo_excavacion * profundidad
densidad_suelo = 1800  # kg/m³
peso_total = volumen * densidad_suelo
costo_excavacion = volumen * 150  # Q 150 por m³

# OUTPUT
print("\n" + "-" * 70)
print("RESULTADOS")
print("-" * 70)
print(f"Dimensiones fundación: {ancho:.2f} × {largo:.2f} × {profundidad:.2f} m")
print(f"Espacio de trabajo: {espacio_trabajo:.2f} m c/lado")
print(f"Área excavación: {ancho_excavacion:.2f} × {largo_excavacion:.2f} m")
print(f"Volumen: {volumen:.2f} m³")
print(f"Peso de suelo: {peso_total:,.0f} kg ({peso_total/1000:,.0f} toneladas)")
print(f"Costo de excavación: Q {costo_excavacion:,.2f}")
print("=" * 70)

