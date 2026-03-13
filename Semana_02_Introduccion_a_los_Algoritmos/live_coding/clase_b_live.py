# ================================================
# LIVE CODING - CLASE B: Verificador de Columna
# ================================================
# Demostración: Pseudocódigo → Flowchart → Código

print("=" * 60)
print("VERIFICADOR DE COLUMNA")
print("=" * 60)

# Entrada de datos
print("\nIngresa los datos de la columna:")
carga = float(input("  Carga actuante (kg): "))
area = float(input("  Área de sección (cm²): "))
f_c = float(input("  f'c del concreto (kg/cm²): "))

# Factor de seguridad
fs = 1.5

# Cálculo
capacidad = f_c * area * fs

# Mostrar datos
print("\n" + "-" * 60)
print("DATOS INGRESADOS:")
print("-" * 60)
print(f"  Carga actuante:  {carga:>12,.0f} kg")
print(f"  Área sección:    {area:>12,.2f} cm²")
print(f"  f'c:             {f_c:>12,.0f} kg/cm²")
print(f"  Factor seguridad:{fs:>12,.1f}")
print(f"  Capacidad total: {capacidad:>12,.0f} kg")

# Decisión
print("\n" + "-" * 60)
print("VERIFICACIÓN:")
print("-" * 60)

if carga <= capacidad:
    print("  ✓ RESULTADO: PASA")
    margen = capacidad - carga
    pct = (margen / capacidad) * 100
    print(f"  Margen: {margen:,.0f} kg ({pct:.1f}%)")
else:
    print("  ✗ RESULTADO: FALLA")
    deficit = carga - capacidad
    pct = (deficit / carga) * 100
    print(f"  Deficit: {deficit:,.0f} kg ({pct:.1f}%)")

print("=" * 60)

