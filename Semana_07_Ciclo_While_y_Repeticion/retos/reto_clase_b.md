# Reto Clase B - Semana 7 - Adivina Mi Número

## Descripción

Juego: computer "piensa" en un número (1-100), 
usuario adivina con pistas.

Aprenderemos while con condición de salida.

## Solución

```python
import random

numero_secreto = random.randint(1, 100)
adivinanzas = 0
adivinado = False

while not adivinado:
    intento = int(input("Adivina el número (1-100): "))
    adivinanzas += 1
    
    if intento < numero_secreto:
        print("El número es MAYOR")
    elif intento > numero_secreto:
        print("El número es MENOR")
    else:
        print(f"¡Correcto! Te tomó {adivinanzas} intentos")
        adivinado = True
```

