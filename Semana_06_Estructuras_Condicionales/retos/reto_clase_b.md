# Reto: Selector de Concreto

Recomendar f'c según tipo de estructura

```python
estructura = input("Tipo (columna/viga/losa): ").lower()

if estructura == "columna":
    f_c = 280
elif estructura == "viga":
    f_c = 280
elif estructura == "losa":
    f_c = 210
else:
    f_c = 210

print(f"f'c recomendado: {f_c} kg/cm²")
```

