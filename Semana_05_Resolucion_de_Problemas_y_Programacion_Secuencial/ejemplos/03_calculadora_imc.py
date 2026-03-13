# ================================================
# EJEMPLO 3: Calculador de IMC (Salud y Seguridad)
# ================================================
# Aplicación: Control de salud de obreros

print("=" * 70)
print("CALCULADOR DE ÍNDICE DE MASA CORPORAL (IMC)")
print("=" * 70)

# INPUT
print("\nIngresa datos del trabajador:")
nombre = input("  Nombre: ")
peso_kg = float(input("  Peso (kg): "))
altura_m = float(input("  Altura (m): "))

# PROCESS
imc = peso_kg / (altura_m ** 2)

# Clasificación
if imc < 18.5:
    clasificacion = "Bajo peso"
    recomendacion = "Aumentar nutrición"
elif imc < 25:
    clasificacion = "Peso normal"
    recomendacion = "Mantener condición"
elif imc < 30:
    clasificacion = "Sobrepeso"
    recomendacion = "Revisar alimentación"
else:
    clasificacion = "Obesidad"
    recomendacion = "Consulta médica recomendada"

# OUTPUT
print("\n" + "-" * 70)
print("RESULTADO")
print("-" * 70)
print(f"Nombre: {nombre}")
print(f"Peso: {peso_kg:.1f} kg")
print(f"Altura: {altura_m:.2f} m")
print(f"IMC: {imc:.1f}")
print(f"Clasificación: {clasificacion}")
print(f"Recomendación: {recomendacion}")
print("=" * 70)

