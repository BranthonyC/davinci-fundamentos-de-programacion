# Reto de Clase A: Volumen de Excavación

## Problema

Calcular volumen de excavación de una fundación rectangular con espacio de trabajo.

## Código

```python
print("=== VOLUMEN DE EXCAVACIÓN ===\n")

# INPUT
ancho = float(input("Ancho (m): "))
largo = float(input("Largo (m): "))
profundidad = float(input("Profundidad (m): "))

# PROCESS
espacio = 0.5
ancho_total = ancho + (2 * espacio)
largo_total = largo + (2 * espacio)
volumen = ancho_total * largo_total * profundidad

# OUTPUT
print(f"\nVolumen: {volumen:.2f} m³")
print(f"Peso (suelo): {volumen * 1800:,.0f} kg")
```

