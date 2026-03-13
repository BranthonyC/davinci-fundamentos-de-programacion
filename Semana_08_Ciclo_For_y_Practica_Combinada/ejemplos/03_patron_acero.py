# Tabla de Espaciamiento de Acero
print("=" * 60)
print("TABLA - ESPACIAMIENTO DE ACERO")
print("Acero Ø 3/8\", Fs = 1400 kg/cm²")
print("=" * 60)

print(f"\n{'Espaciamiento':<18} {'# Barras/m':<15} {'Área/m²':<15}")
print("-" * 60)

area_barra = 0.71  # cm² para Ø 3/8"

for espaciamiento in range(10, 35, 5):
    num_barras = 100 / espaciamiento
    area_total = (num_barras * area_barra) / 100
    print(f"{espaciamiento} cm {num_barras:>12.1f} {area_total:>14.3f} cm²/m²")

print("=" * 60)
