# Agregar Pisos hasta Límite de Carga
print("=== AGREGADOR DE PISOS ===\n")

carga_piso = 500  # kg
carga_max = 5000  # kg máxima
pisos = 0
carga_total = 0

while carga_total + carga_piso <= carga_max:
    pisos += 1
    carga_total += carga_piso
    print(f"Piso {pisos}: Carga = {carga_total} kg")

print(f"\nMáximo pisos: {pisos}")
