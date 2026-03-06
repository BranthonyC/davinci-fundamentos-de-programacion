# Ciclos Anidados

## Definición

Un ciclo anidado es un ciclo dentro de otro ciclo. El ciclo interno se ejecuta completamente para cada iteración del ciclo externo.

## Estructura Básica

```python
for i in rango_externo:
    for j in rango_interno:
        # Código que se ejecuta
        # i · j veces en total
```

## Flujo de Ejecución

```
Iteración 1 del ciclo externo (i=0)
  ├─ Iteración 1 del ciclo interno (j=0)
  ├─ Iteración 2 del ciclo interno (j=1)
  └─ Iteración 3 del ciclo interno (j=2)
Iteración 2 del ciclo externo (i=1)
  ├─ Iteración 1 del ciclo interno (j=0)
  ├─ Iteración 2 del ciclo interno (j=1)
  └─ Iteración 3 del ciclo interno (j=2)
```

## Ejemplo Simple: 3x3

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(f"({i},{j})", end=" ")
    print()

# Salida:
# (1,1) (1,2) (1,3)
# (2,1) (2,2) (2,3)
# (3,1) (3,2) (3,3)
```

## Casos de Uso

### 1. Tabla de Multiplicar

```python
n = 9
for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(f"{i*j:3d}", end=" ")
    print()
```

### 2. Matriz de Números

```python
for fila in range(1, 4):
    for columna in range(1, 4):
        print(f"[{fila},{columna}]", end=" ")
    print()
```

### 3. Búsqueda en Matriz

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

numero = 5
encontrado = False

for i in range(len(matriz)):
    for j in range(len(matriz[i])):
        if matriz[i][j] == numero:
            print(f"Encontrado en posición ({i},{j})")
            encontrado = True

if not encontrado:
    print("Número no encontrado")
```

## Patrones Comunes

### Patrón 1: Triángulo

```python
n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

# Salida:
# *
# * *
# * * *
# * * * *
# * * * * *
```

### Patrón 2: Cuadrado

```python
n = 4
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("#", end=" ")
        else:
            print(" ", end=" ")
    print()

# Salida:
# # # # #
# #     #
# #     #
# # # # #
```

### Patrón 3: Diagonal

```python
n = 5
for i in range(n):
    for j in range(n):
        if i == j:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Salida:
# *
#   *
#     *
#       *
#         *
```

## Ciclos Anidados Múltiples (3D)

```python
for x in range(2):
    for y in range(2):
        for z in range(2):
            print(f"({x},{y},{z})", end=" ")
        print()
    print("---")

# Salida:
# (0,0,0) (0,0,1)
# (0,1,0) (0,1,1)
# ---
# (1,0,0) (1,0,1)
# (1,1,0) (1,1,1)
# ---
```

## Combinando Ciclos Anidados con Condicionales

```python
# Tabla de multiplicar (solo pares)
for i in range(1, 6):
    for j in range(1, 6):
        if (i * j) % 2 == 0:  # Solo si es par
            print(f"{i*j:2d}", end=" ")
        else:
            print(f"  ", end=" ")
    print()
```

## Break y Continue en Ciclos Anidados

### Break
Solo rompe el ciclo más interno:

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            break  # Sale del ciclo j
        print(f"({i},{j})", end=" ")
    print()

# Salida:
# (0,0)
# (1,0)
# (2,0)
```

### Continue
Solo continúa el ciclo más interno:

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            continue  # Salta j=1
        print(f"({i},{j})", end=" ")
    print()

# Salida:
# (0,0) (0,2)
# (1,0) (1,2)
# (2,0) (2,2)
```

## Errores Comunes

### Error 1: Indentación
```python
for i in range(3):
for j in range(3):  # ❌ Debe estar más indentado
    print(i, j)

# Correcto:
for i in range(3):
    for j in range(3):  # ✓ Debe estar indentado
        print(i, j)
```

### Error 2: Confundir niveles
```python
for i in range(3):
    for j in range(3):
        print(i, j)
print("Esto se ejecuta después de todo")  # ¿Dónde?
```

## Eficiencia

Ciclos anidados pueden ser lentos:
- 1 ciclo: 1000 iteraciones
- 2 ciclos: 1000 × 1000 = 1,000,000 iteraciones
- 3 ciclos: 1,000 × 1,000 × 1,000 = 1,000,000,000 iteraciones

**Consejo**: Optimiza lógica cuando sea posible.

## Resumen

- Ciclos anidados repiten múltiples veces
- Úsalos para matrices, patrones y búsquedas
- Cuidado con indentación
- Atención a eficiencia
