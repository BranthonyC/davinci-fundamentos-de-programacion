# Listas en Python como Estructura de Datos

## Introducción

Las listas son la estructura de datos fundamental para problemas de mediana escala. Permiten almacenar múltiples elementos relacionados.

## Operaciones Básicas

### Crear una Lista
```python
# Lista vacía
estudiantes = []

# Lista con elementos
numeros = [1, 2, 3, 4, 5]

# Lista mixta
datos = [1, "texto", 3.14, True]
```

### Agregar Elementos
```python
lista = [1, 2, 3]

# append: Agrega al final
lista.append(4)  # [1, 2, 3, 4]

# insert: Agrega en posición
lista.insert(1, 99)  # [1, 99, 2, 3, 4]
```

### Acceder a Elementos
```python
lista = ['a', 'b', 'c', 'd']

# Índice positivo (comienza en 0)
lista[0]  # 'a'
lista[2]  # 'c'

# Índice negativo (desde final)
lista[-1]  # 'd'
lista[-2]  # 'c'
```

### Modificar Elementos
```python
lista = [1, 2, 3]
lista[1] = 99
# [1, 99, 3]
```

### Eliminar Elementos
```python
lista = [1, 2, 3, 4, 5]

# pop: Elimina por índice
lista.pop(2)  # Elimina 3, retorna 3
# [1, 2, 4, 5]

# remove: Elimina por valor
lista.remove(4)  # Elimina el 4
# [1, 2, 5]

# del: Elimina por índice
del lista[0]
# [2, 5]
```

### Información de Listas
```python
lista = [1, 2, 3, 2, 5]

# len: Tamaño
len(lista)  # 5

# count: Contar ocurrencias
lista.count(2)  # 2

# index: Posición de elemento
lista.index(3)  # 2 (posición)

# in: Verificar si existe
2 in lista  # True
10 in lista  # False
```

### Ordenamiento y Búsqueda
```python
lista = [3, 1, 4, 1, 5, 9]

# sort: Ordena lista (modifica)
lista.sort()
# [1, 1, 3, 4, 5, 9]

# sorted: Retorna copia ordenada
copia_ordenada = sorted(lista, reverse=True)
# [9, 5, 4, 3, 1, 1]

# min/max
min([3, 1, 4])  # 1
max([3, 1, 4])  # 4
```

## Listas de Diccionarios

Estructura común para mediana escala:

```python
estudiantes = [
    {'id': 1, 'nombre': 'Juan', 'edad': 20},
    {'id': 2, 'nombre': 'Ana', 'edad': 21},
    {'id': 3, 'nombre': 'Bob', 'edad': 19},
]

# Acceder
estudiantes[0]  # {'id': 1, ...}
estudiantes[0]['nombre']  # 'Juan'

# Iterar
for est in estudiantes:
    print(est['nombre'])

# Buscar
for est in estudiantes:
    if est['nombre'] == 'Ana':
        print(f"Encontrado: {est}")
```

## Iteración sobre Listas

### For Simple
```python
for elemento in lista:
    print(elemento)
```

### For con Índice
```python
for i in range(len(lista)):
    print(f"{i}: {lista[i]}")
```

### Enumerate
```python
for i, elemento in enumerate(lista):
    print(f"{i}: {elemento}")
```

## Slicing (Rebanadas)

Extraer porciones de listas:

```python
lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# [inicio:fin:paso]
lista[2:5]      # [2, 3, 4]
lista[:3]       # [0, 1, 2]
lista[5:]       # [5, 6, 7, 8, 9]
lista[::2]      # [0, 2, 4, 6, 8]
lista[::-1]     # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

## Copias de Listas

### Copia Superficial
```python
lista1 = [1, 2, 3]
lista2 = lista1  # Misma referencia

lista1.append(4)
print(lista2)  # [1, 2, 3, 4] - afectada

# Para copiar:
lista2 = lista1.copy()
lista1.append(4)
print(lista2)  # [1, 2, 3] - no afectada
```

## Métodos Útiles

| Método | Descripción |
|---|---|
| `append(x)` | Agrega al final |
| `extend(lista)` | Agrega múltiples |
| `insert(i, x)` | Inserta en posición |
| `remove(x)` | Elimina primer x |
| `pop(i)` | Elimina y retorna |
| `clear()` | Vacía lista |
| `index(x)` | Índice de x |
| `count(x)` | Cuenta x |
| `sort()` | Ordena |
| `reverse()` | Invierte orden |
| `copy()` | Copia |

## Ejemplos Prácticos

### Buscar Elemento
```python
def buscar(lista, valor):
    for elemento in lista:
        if elemento == valor:
            return True
    return False
```

### Filtrar Lista
```python
def obtener_pares(numeros):
    pares = []
    for num in numeros:
        if num % 2 == 0:
            pares.append(num)
    return pares
```

### Transformar Lista
```python
def duplicar(numeros):
    resultado = []
    for num in numeros:
        resultado.append(num * 2)
    return resultado
```

## Conclusión

Las listas son herramientas potentes. Dominarlas es clave para problemas de mediana escala.
