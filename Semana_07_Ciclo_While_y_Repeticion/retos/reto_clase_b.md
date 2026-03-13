# Reto: Verificador de Muestras

Verificar 3 muestras de concreto

```python
contador = 0
aprobadas = 0

while contador < 3:
    f_c = float(input(f"Muestra {contador+1}: "))
    if f_c >= 210:
        aprobadas += 1
    contador += 1

print(f"Aprobadas: {aprobadas}/3")
```

