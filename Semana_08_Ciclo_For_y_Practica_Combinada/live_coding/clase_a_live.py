# For Loop - Tabla de Vigas
print("TABLA DE PESOS VIGAS")
print("-" * 40)

for largo in range(3, 11):
    vol = largo * 0.25 * 0.35
    peso = vol * 2400
    print(f"{largo}m: {peso:.0f} kg")
