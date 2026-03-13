# Reporte de Presupuesto por Partida
print("=" * 60)
print("REPORTE DE PRESUPUESTO")
print("=" * 60)

partidas = {
    "Excavación": 50000,
    "Concreto": 75000,
    "Acero": 45000,
    "Mano de obra": 120000,
    "Acabados": 35000
}

print(f"\n{'Partida':<25} {'Costo':>15} {'Estado':<10}")
print("-" * 60)

total = 0
para_revisar = 0

for partida, costo in partidas.items():
    total += costo
    if costo > 50000:
        estado = "⚠ Alto"
        para_revisar += 1
    else:
        estado = "OK"
    print(f"{partida:<25} Q {costo:>12,.2f}  {estado}")

print("-" * 60)
print(f"{'TOTAL':<25} Q {total:>12,.2f}")
print(f"\nPartidas para revisar: {para_revisar}")
print("=" * 60)
