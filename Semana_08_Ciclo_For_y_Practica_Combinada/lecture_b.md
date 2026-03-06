# Clase B: Ciclos Anidados e Integración de Estructuras

## Ciclos Anidados con Condicionales

### Ejemplo 1: Números Pares en Rango

```python
for numero in range(1, 11):
    if numero % 2 == 0:
        print(numero, end=" ")

# 2 4 6 8 10
```

### Ejemplo 2: Suma Condicional

```python
suma_pares = 0

for numero in range(1, 21):
    if numero % 2 == 0:
        suma_pares = suma_pares + numero

print(f"Suma de pares: {suma_pares}")  # 110
```

---

## Ciclos Anidados Complejos

### Tabla de Multiplicar (1-10)

```python
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i:2} x {j:2} = {i*j:3}", end="  ")
    print()
```

---

## Problema: Cuadrado Hueco

```python
n = 5

for fila in range(1, n + 1):
    for columna in range(1, n + 1):
        if fila == 1 or fila == n or columna == 1 or columna == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()
```

**Salida:**
```
*****
*   *
*   *
*   *
*****
```

---

## Problema: Suma de Columnas

```python
n = 3
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for col in range(n):
    suma = 0
    for fila in range(n):
        suma = suma + matriz[fila][col]
    print(f"Suma columna {col + 1}: {suma}")
```

---

## break y continue en for

### break en for

```python
for i in range(10):
    if i == 5:
        break
    print(i)

# 0, 1, 2, 3, 4
```

### continue en for

```python
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

# 1, 3, 5, 7, 9
```

---

## Ejercicio Integrador: Fibonacci

```python
n = 10
a, b = 0, 1

print("Serie Fibonacci:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

# 0 1 1 2 3 5 8 13 21 34
```

---

## Ejercicio: Números Primos

```python
numero = int(input("¿Es primo? "))
es_primo = True

if numero < 2:
    es_primo = False
else:
    for i in range(2, numero):
        if numero % i == 0:
            es_primo = False
            break

if es_primo:
    print(f"{numero} es primo")
else:
    print(f"{numero} no es primo")
```

---

## Resumen: Cuándo Usar Qué

```
while: Condición desconocida
for:   Número conocido de iteraciones
if:    Decisión única
```

