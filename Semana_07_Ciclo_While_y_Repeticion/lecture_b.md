# Clase B: Patrones con while y Ejercicios Prácticos

## Patrón 1: Suma de N Números

```python
n = int(input("¿Cuántos números? "))
suma = 0
contador = 0

while contador < n:
    numero = int(input(f"Número {contador + 1}: "))
    suma = suma + numero
    contador = contador + 1

promedio = suma / n
print(f"Suma: {suma}")
print(f"Promedio: {promedio}")
```

---

## Patrón 2: Buscar Número

```python
numero_secreto = 42
intento = None

while intento != numero_secreto:
    intento = int(input("Adivina el número: "))
    
    if intento < numero_secreto:
        print("Muy bajo")
    elif intento > numero_secreto:
        print("Muy alto")
    else:
        print("¡Correcto!")
```

---

## Patrón 3: Validación Repetida

```python
while True:
    try:
        edad = int(input("Edad (0-150): "))
        
        if 0 <= edad <= 150:
            print(f"Edad válida: {edad}")
            break
        else:
            print("Fuera de rango")
    except ValueError:
        print("Debes ingresar un número")
```

---

## Patrón 4: Tabla de Multiplicar

```python
numero = int(input("¿Tabla de cuál número? "))
multiplicador = 1

while multiplicador <= 10:
    resultado = numero * multiplicador
    print(f"{numero} x {multiplicador} = {resultado}")
    multiplicador += 1
```

---

## Patrón 5: Máximo y Mínimo

```python
cantidad = int(input("¿Cuántos números? "))
contador = 0
maximo = None
minimo = None

while contador < cantidad:
    numero = int(input(f"Número {contador + 1}: "))
    
    if contador == 0:
        maximo = numero
        minimo = numero
    else:
        if numero > maximo:
            maximo = numero
        if numero < minimo:
            minimo = numero
    
    contador += 1

print(f"Máximo: {maximo}")
print(f"Mínimo: {minimo}")
```

---

## Ejercicio: Juego de Números

```python
import random

numero_secreto = random.randint(1, 100)
intentos = 0

print("¡Adivina el número entre 1 y 100!")

while True:
    intento = int(input("Tu intento: "))
    intentos += 1
    
    if intento < numero_secreto:
        print("Muy bajo")
    elif intento > numero_secreto:
        print("Muy alto")
    else:
        print(f"¡Ganaste en {intentos} intentos!")
        break
```

---

## Resumen de Patrones

1. **Acumulador:** Suma valores
2. **Contador:** Cuenta iteraciones
3. **Búsqueda:** Encuentra un valor
4. **Validación:** Asegura entrada válida
5. **Estadísticas:** Máximo, mínimo, promedio

