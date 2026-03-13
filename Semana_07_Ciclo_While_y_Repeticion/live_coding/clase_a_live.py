# While Loop - Acumulador
total = 0
while True:
    precio = float(input("Precio (0 termina): "))
    if precio == 0:
        break
    total += precio

print(f"Total: {total}")
