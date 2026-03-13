# Reto: Clasificador de Suelos

Clasificar suelo por índice de plasticidad

```python
ip = float(input("Índice de plasticidad: "))

if ip < 15:
    tipo = "Arena"
    fundación = "Zapatas"
elif ip < 30:
    tipo = "Limo"
    fundación = "Zapatas reforzadas"
else:
    tipo = "Arcilla"
    fundación = "Pilas"

print(f"Tipo: {tipo}")
print(f"Fundación recomendada: {fundación}")
```

