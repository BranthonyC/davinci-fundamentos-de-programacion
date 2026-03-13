# Reto: Acumulador de Costos

Sumar costos hasta que usuario ingrese 0

```python
total = 0
while True:
    precio = float(input("Precio (0 termina): "))
    if precio == 0:
        break
    total += precio

print(f"Total: Q {total:,.2f}")
```

