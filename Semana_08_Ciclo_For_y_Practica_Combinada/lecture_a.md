# Clase A: Ciclo for - Repetición sobre Secuencias

## ¿Qué es un Ciclo for?

El ciclo `for` itera sobre una secuencia (números, cadenas, listas).

**Cuando usar:**
- Sabes cuántas veces repetir
- Necesitas iterar sobre elementos

---

## Ciclo for con range()

### Sintaxis

```python
for variable in range(inicio, fin, paso):
    # instrucciones
```

### range() - Generar Secuencia

```python
# range(fin)
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(inicio, fin)
for i in range(2, 5):
    print(i)  # 2, 3, 4

# range(inicio, fin, paso)
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8
```

---

## Ejemplos Básicos

### Tabla de Multiplicar

```python
numero = 5

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
```

### Suma de 1 a N

```python
n = 10
suma = 0

for i in range(1, n + 1):
    suma = suma + i

print(f"Suma: {suma}")  # 55
```

---

## Iteración sobre Cadenas

```python
palabra = "Python"

for letra in palabra:
    print(letra)

# P, y, t, h, o, n
```

---

## Ciclos Anidados

```python
# Tabla de 3x3
for fila in range(1, 4):
    for columna in range(1, 4):
        print(f"({fila},{columna})", end=" ")
    print()  # Nueva línea
```

**Salida:**
```
(1,1) (1,2) (1,3) 
(2,1) (2,2) (2,3) 
(3,1) (3,2) (3,3)
```

---

## Patrones: Figuras

### Triángulo

```python
n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()
```

**Salida:**
```
*
**
***
****
*****
```

---

## for vs while

| for | while |
|-----|-------|
| Cuando sabes cuántas veces | Cuando no sabes |
| Más legible | Más flexible |
| Itera sobre secuencias | Cualquier condición |

---

## Próxima Clase B

Ciclos anidados y problemas más complejos.

