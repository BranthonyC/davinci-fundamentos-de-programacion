# Reto Clase B - Semana 8 - FizzBuzz

## Descripción

Clásico problema: números 1-100, pero:
- Si divisible por 3: "Fizz"
- Si divisible por 5: "Buzz"
- Si divisible por ambos: "FizzBuzz"
- Si no: el número

Aprenderemos for loops con condicionales.

## Solución

```python
for numero in range(1, 101):
    if numero % 3 == 0 and numero % 5 == 0:
        print("FizzBuzz")
    elif numero % 3 == 0:
        print("Fizz")
    elif numero % 5 == 0:
        print("Buzz")
    else:
        print(numero)
```

