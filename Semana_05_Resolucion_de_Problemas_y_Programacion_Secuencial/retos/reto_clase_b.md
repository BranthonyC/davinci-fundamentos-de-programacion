# Reto de Clase B: Presupuesto de Losa

## Problema

Calcular presupuesto COMPLETO de una losa: concreto, acero, mano de obra.

## Código

```python
print("=== PRESUPUESTO DE LOSA ===\n")

# INPUT
area = float(input("Área (m²): "))
espesor = float(input("Espesor (m): "))

# PROCESS
volumen = area * espesor
concreto_kg = volumen * 2400
acero_kg = area * 15
costo_concreto = concreto_kg * 5
costo_acero = acero_kg * 20
costo_labor = area * 200
total = costo_concreto + costo_acero + costo_labor

# OUTPUT
print(f"\nConcreto: {concreto_kg:,.0f} kg = Q {costo_concreto:,.2f}")
print(f"Acero: {acero_kg:,.0f} kg = Q {costo_acero:,.2f}")
print(f"Mano obra: Q {costo_labor:,.2f}")
print(f"TOTAL: Q {total:,.2f}")
```

