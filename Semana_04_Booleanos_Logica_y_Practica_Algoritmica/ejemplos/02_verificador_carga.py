# ================================================
# EJEMPLO 2: Verificador de Carga en Columna
# ================================================

print("=" * 70)
print("VERIFICADOR DE CARGA - COLUMNA")
print("=" * 70)

# Entrada
print("\nIngresa datos:")
carga = float(input("  Carga actuante (kg): "))
capacidad = float(input("  Capacidad (kg): "))

# Cálculo
fs = capacidad / carga
fs_minimo = 1.5

# Reporte
print("\n" + "-" * 70)
print("RESULTADO")
print("-" * 70)
print(f"Carga actuante: {carga:>15,.0f} kg")
print(f"Capacidad:      {capacidad:>15,.0f} kg")
print(f"Factor de seg.: {fs:>15.2f}")
print(f"Mínimo requer.: {fs_minimo:>15.2f}")
print("-" * 70)

if fs >= 2.0:
    print("✓ MUY SEGURO (FS >= 2.0)")
    estado = "EXCELENTE"
elif fs >= 1.5:
    print("✓ SEGURO (FS >= 1.5)")
    estado = "ACEPTABLE"
elif fs >= 1.0:
    print("⚠ CRÍTICO (FS < 1.5)")
    estado = "REQUIERE REVISION"
else:
    print("✗ FALLA SEGURA (FS < 1.0)")
    estado = "RECHAZADO"

print(f"Estado: {estado}")

if fs < 1.5:
    deficit = carga - (capacidad / fs_minimo)
    print(f"Aumentar capacidad: {deficit:,.0f} kg")

print("=" * 70)

