# Range e Iterables en Python

## ¿Qué es un Iterable?

Un iterable es cualquier objeto que puede ser usado en un ciclo for. Contiene una secuencia de elementos.

## Tipos de Iterables

### 1. Range
Genera secuencias numéricas.

```python
range(5)           # 0, 1, 2, 3, 4
range(2, 7)        # 2, 3, 4, 5, 6
range(0, 20, 3)    # 0, 3, 6, 9, 12, 15, 18
range(10, 0, -2)   # 10, 8, 6, 4, 2
```

### 2. Listas
Colecciones ordenadas de elementos.

```python
numeros = [1, 2, 3, 4, 5]
frutas = ["manzana", "plátano", "naranja"]

for num in numeros:
    print(num)

for fruta in frutas:
    print(fruta)
```

### 3. Strings
Secuencias de caracteres.

```python
palabra = "Python"
for letra in palabra:
    print(letra)

# Salida:
# P
# y
# t
# h
# o
# n
```

### 4. Tuplas
Listas inmutables (no se pueden modificar).

```python
coordenadas = (10, 20, 30)
for coord in coordenadas:
    print(coord)
```

### 5. Diccionarios
Pares clave-valor.

```python
persona = {"nombre": "Juan", "edad": 25, "país": "Guatemala"}

# Itera sobre claves
for clave in persona:
    print(clave)

# Itera sobre clave y valor
for clave, valor in persona.items():
    print(f"{clave}: {valor}")
```

## Range en Profundidad

### Sintaxis Completa
```python
range([inicio], fin [, paso])
```

### Parámetros
- **inicio**: Primer valor (por defecto 0)
- **fin**: Último valor (NO incluido)
- **paso**: Incremento (por defecto 1)

### Ejemplos Comunes

#### Números 1 a 10
```python
for i in range(1, 11):
    print(i)
```

#### Números pares 0 a 20
```python
for i in range(0, 21, 2):
    print(i)
```

#### Números impares 1 a 19
```python
for i in range(1, 20, 2):
    print(i)
```

#### Números al revés 10 a 1
```python
for i in range(10, 0, -1):
    print(i)
```

#### Alfabeto
```python
for i in range(ord('a'), ord('z') + 1):
    print(chr(i))
```

## Enumerate - Índice y Elemento

Cuando necesitas índice y valor:

```python
frutas = ["manzana", "plátano", "naranja"]

# Sin enumerate (más trabajo)
for i in range(len(frutas)):
    print(f"{i}: {frutas[i]}")

# Con enumerate (más limpio)
for i, fruta in enumerate(frutas):
    print(f"{i}: {fruta}")

# Con inicio personalizado
for i, fruta in enumerate(frutas, 1):  # Comienza en 1
    print(f"{i}: {fruta}")
```

## Zip - Combinar Iterables

Itera sobre múltiples secuencias simultáneamente:

```python
nombres = ["Ana", "Bob", "Carlos"]
edades = [25, 30, 35]
ciudades = ["CDMX", "Cancún", "Oaxaca"]

for nombre, edad, ciudad in zip(nombres, edades, ciudades):
    print(f"{nombre} ({edad}) vive en {ciudad}")

# Salida:
# Ana (25) vive en CDMX
# Bob (30) vive en Cancún
# Carlos (35) vive en Oaxaca
```

## Reversed - Orden Inverso

Itera en orden reverso:

```python
numeros = [1, 2, 3, 4, 5]

for num in reversed(numeros):
    print(num)

# Salida: 5, 4, 3, 2, 1
```

## Sorted - Orden Personalizado

Itera en orden específico:

```python
numeros = [3, 1, 4, 1, 5, 9]

for num in sorted(numeros):
    print(num)

# Salida: 1, 1, 3, 4, 5, 9

# Al revés
for num in sorted(numeros, reverse=True):
    print(num)

# Salida: 9, 5, 4, 3, 1, 1
```

## Tabla Comparativa

| Iterable | Sintaxis | Notas |
|---|---|---|
| range() | `range(5)` | Números secuenciales |
| Lista | `[1, 2, 3]` | Mutable |
| String | `"hola"` | Secuencia de caracteres |
| Tupla | `(1, 2, 3)` | Inmutable |
| Diccionario | `{"a": 1}` | Clave-valor |

## Mejores Prácticas

1. **Usa range() para números** - Es eficiente y claro
2. **Usa for directo para listas** - No necesitas índices
3. **Usa enumerate() si necesitas índice** - Más que `range(len())`
4. **Usa zip() para múltiples listas** - Código más limpio
5. **Usa reversed() para orden inverso** - Legible

## Conclusión

Python proporciona múltiples formas de iterar. Elige la que hace tu código más claro y eficiente.
