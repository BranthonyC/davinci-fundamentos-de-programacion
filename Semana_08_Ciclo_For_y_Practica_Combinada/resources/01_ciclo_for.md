# Ciclo For - Iteración Definitiva

## Definición

El ciclo **for** itera sobre una secuencia (lista, rango, string, etc). Es ideal cuando sabes el número exacto de iteraciones.

## Sintaxis General

```python
for variable in secuencia:
    # Bloque de código
    instrucción 1
    instrucción 2
```

## Cómo Funciona

```
Para cada elemento en la secuencia:
    1. Asigna elemento a variable
    2. Ejecuta bloque de código
    3. Pasa al siguiente elemento
Cuando no hay más elementos: Fin
```

## Ventajas sobre While

| Aspecto | While | For |
|---|---|---|
| Iteraciones conocidas | Incómodo | Natural |
| Código | Más largo | Conciso |
| Seguridad | Riesgo de infinito | Seguro |
| Legibilidad | Variable | Muy clara |

## Ejemplos Básicos

### Ejemplo 1: Números del 1 al 5
```python
for numero in range(1, 6):
    print(numero)

# Salida:
# 1
# 2
# 3
# 4
# 5
```

### Ejemplo 2: Letras de una Palabra
```python
palabra = "hola"
for letra in palabra:
    print(letra)

# Salida:
# h
# o
# l
# a
```

### Ejemplo 3: Elementos de una Lista
```python
colores = ["rojo", "verde", "azul"]
for color in colores:
    print(color)

# Salida:
# rojo
# verde
# azul
```

## Usando el Índice

Cuando necesitas el índice además del elemento:

```python
frutas = ["manzana", "plátano", "naranja"]

# Opción 1: Con range y len
for i in range(len(frutas)):
    print(f"{i}: {frutas[i]}")

# Opción 2: Con enumerate (más moderna)
for i, fruta in enumerate(frutas):
    print(f"{i}: {fruta}")

# Salida:
# 0: manzana
# 1: plátano
# 2: naranja
```

## Range en Detalle

### range(n)
Genera 0 a n-1:
```python
for i in range(3):
    print(i)
# Salida: 0, 1, 2
```

### range(inicio, fin)
Genera inicio a fin-1:
```python
for i in range(2, 5):
    print(i)
# Salida: 2, 3, 4
```

### range(inicio, fin, paso)
Genera con incremento personalizado:
```python
for i in range(0, 10, 2):
    print(i)
# Salida: 0, 2, 4, 6, 8
```

### Números negativos
```python
for i in range(5, 0, -1):
    print(i)
# Salida: 5, 4, 3, 2, 1
```

## Operadores de Control

### Break
Salir del ciclo inmediatamente:
```python
for i in range(10):
    if i == 5:
        break
    print(i)
# Salida: 0, 1, 2, 3, 4
```

### Continue
Saltar a la siguiente iteración:
```python
for i in range(5):
    if i == 2:
        continue
    print(i)
# Salida: 0, 1, 3, 4
```

### Else
Se ejecuta si el ciclo completa sin break:
```python
for i in range(3):
    print(i)
else:
    print("Ciclo completado")

# Salida:
# 0
# 1
# 2
# Ciclo completado
```

## Ciclos Anidados

For dentro de for:

```python
# Tabla de multiplicar 3x3
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i*j}", end="\t")
    print()

# Salida:
# 1	2	3
# 2	4	6
# 3	6	9
```

## Errores Comunes

### Error 1: Olvidar dos puntos
```python
for i in range(5)  # ❌ Falta :
    print(i)

# Correcto:
for i in range(5):  # ✓
    print(i)
```

### Error 2: Indentación
```python
for i in range(3):
print(i)  # ❌ No indentado

# Correcto:
for i in range(3):
    print(i)  # ✓ Indentado
```

### Error 3: Confundir range(n)
```python
for i in range(5):
    print(i)
# Imprime: 0, 1, 2, 3, 4 (NO 1 a 5)

# Para 1 a 5:
for i in range(1, 6):
    print(i)
```

## Cuándo Usar For

- ✓ Sabes cuántas iteraciones
- ✓ Iteras sobre una secuencia
- ✓ Usas números secuenciales
- ✗ No sabes número de iteraciones (usa while)
- ✗ Condición compleja (considera while)

## Conclusión

For es más seguro, conciso y legible que while cuando conoces el número de iteraciones. Úsalo siempre que puedas.
