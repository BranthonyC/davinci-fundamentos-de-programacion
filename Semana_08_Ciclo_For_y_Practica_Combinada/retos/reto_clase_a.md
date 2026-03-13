# Reto: Tabla de Pesos de Vigas

Generar tabla de pesos de vigas por longitud

```python
print("TABLA DE PESOS - VIGAS")
for largo in range(3, 11):
    vol = largo * 0.25 * 0.35
    peso = vol * 2400
    print(f"{largo}m: {peso:.0f} kg")
```

