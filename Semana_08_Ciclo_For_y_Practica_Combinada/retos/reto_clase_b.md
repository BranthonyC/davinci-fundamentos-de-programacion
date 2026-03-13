# Reto: Reporte de Presupuesto

Listar costos de materiales y flagear los > Q50,000

```python
items = {"Concreto": 75000, "Acero": 45000, "Labor": 120000}

print("PRESUPUESTO POR PARTIDA:")
total = 0
for nombre, costo in items.items():
    flag = "⚠" if costo > 50000 else " "
    print(f"{flag} {nombre}: Q {costo:,.2f}")
    total += costo

print(f"\nTOTAL: Q {total:,.2f}")
```

