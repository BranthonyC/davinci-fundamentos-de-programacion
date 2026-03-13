# Acumulador de Costos de Materiales
print("=== ACUMULADOR DE COSTOS ===\n")

total = 0
contador = 0

while True:
    precio = float(input("Precio (Q) [0 para terminar]: "))
    if precio == 0:
        break
    total += precio
    contador += 1

if contador > 0:
    promedio = total / contador
    print(f"\nTotal: Q {total:,.2f}")
    print(f"Materiales: {contador}")
    print(f"Promedio: Q {promedio:,.2f}")
