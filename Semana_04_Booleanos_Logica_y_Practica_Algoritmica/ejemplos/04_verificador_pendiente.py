# ================================================
# EJEMPLO 4: Clasificador de Pendiente/Gradiente
# ================================================

print("=" * 70)
print("CLASIFICADOR DE PENDIENTE - TERRENO")
print("=" * 70)

# Entrada
print("\nIngresa datos del terreno:")
diferencia_altura = float(input("  Diferencia de altura (m): "))
distancia_horizontal = float(input("  Distancia horizontal (m): "))

# Cálculo
pendiente_pct = (diferencia_altura / distancia_horizontal) * 100

# Clasificación
if pendiente_pct < 5:
    tipo = "PLANO"
    construccion = "Excelente"
elif pendiente_pct < 15:
    tipo = "SUAVE"
    construccion = "Bueno - requiere nivelación mínima"
elif pendiente_pct < 30:
    tipo = "MODERADO"
    construccion = "Aceptable - requiere terracería"
else:
    tipo = "ESCARPADO"
    construccion = "Difícil - requiere obras especiales"

# Reporte
print("\n" + "-" * 70)
print("RESULTADO")
print("-" * 70)
print(f"Diferencia de altura: {diferencia_altura:>10.2f} m")
print(f"Distancia horizontal: {distancia_horizontal:>10.2f} m")
print(f"Pendiente: {pendiente_pct:>10.1f}%")
print(f"Clasificación: {tipo}")
print(f"Para construcción: {construccion}")
print("=" * 70)

