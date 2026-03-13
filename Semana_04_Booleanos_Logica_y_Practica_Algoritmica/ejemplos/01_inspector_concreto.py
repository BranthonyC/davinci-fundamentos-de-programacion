# ================================================
# EJEMPLO 1: Inspector de Concreto
# ================================================

print("=" * 70)
print("INSPECTOR DE CALIDAD - CONCRETO")
print("=" * 70)

# Entrada
print("\nIngresa datos de la muestra:")
f_c = float(input("  f'c medido (kg/cm²): "))
slump = float(input("  Slump medido (cm): "))
temperatura = float(input("  Temperatura (°C): "))

# Verificaciones
f_c_ok = f_c >= 210
slump_ok = 7 <= slump <= 10
temp_ok = 20 <= temperatura <= 30

# Resultado
muestra_valida = f_c_ok and slump_ok and temp_ok

# Reporte
print("\n" + "-" * 70)
print("VERIFICACIÓN DE CALIDAD")
print("-" * 70)
print(f"f'c:          {f_c:>10.0f} kg/cm² - {'✓ CUMPLE' if f_c_ok else '✗ FALLA'}")
print(f"Slump:        {slump:>10.2f} cm      - {'✓ CUMPLE' if slump_ok else '✗ FALLA'}")
print(f"Temperatura:  {temperatura:>10.1f} °C      - {'✓ ÓPTIMA' if temp_ok else '⚠ ANÓMALA'}")
print("-" * 70)

if muestra_valida:
    print("RESULTADO: ✓ MUESTRA APROBADA")
else:
    print("RESULTADO: ✗ MUESTRA RECHAZADA")

print("=" * 70)

