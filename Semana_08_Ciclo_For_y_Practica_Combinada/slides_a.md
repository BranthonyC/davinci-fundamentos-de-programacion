# Ciclo For - Iteración sobre Secuencias

## Slide 1: Comparativa While vs For
**While**: "Mientras condición sea verdadera"
- Número variable de iteraciones
- Condición explícita
- Más flexible

**For**: "Para cada elemento en..."
- Número conocido de iteraciones
- Más conciso y legible
- Mejor para secuencias

```python
# While: Incertidumbre
contador = 0
while contador < 5:
    print(contador)
    contador = contador + 1

# For: Claridad
for i in range(5):
    print(i)
```

## Slide 2: Sintaxis del For
```python
for variable in secuencia:
    # Bloque que se repite
    instrucción 1
    instrucción 2
```

**Componentes**:
- **for**: Palabra clave
- **variable**: Toma cada valor de la secuencia
- **in**: "En" o "dentro de"
- **secuencia**: Lista, rango, cadena, etc
- **Dos puntos** e **Indentación**: Obligatorios

## Slide 3: Función range()
**range(n)**: Números del 0 al n-1
```python
for i in range(5):
    print(i)
# Salida: 0, 1, 2, 3, 4
```

**range(inicio, fin)**: Números de inicio a fin-1
```python
for i in range(1, 6):
    print(i)
# Salida: 1, 2, 3, 4, 5
```

**range(inicio, fin, paso)**: Con saltos
```python
for i in range(0, 10, 2):
    print(i)
# Salida: 0, 2, 4, 6, 8
```

## Slide 4: Iterando sobre Listas
```python
frutas = ["manzana", "plátano", "naranja"]

for fruta in frutas:
    print(fruta)

# Salida:
# manzana
# plátano
# naranja
```

**Con índice**:
```python
for i in range(len(frutas)):
    print(f"{i}: {frutas[i]}")
```

## Slide 5: Iterando sobre Strings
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

## Slide 6: Ciclos Anidados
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

## Slide 7: Break y Continue en For
**break**: Salir del ciclo
```python
for i in range(10):
    if i == 5:
        break
    print(i)
# Salida: 0, 1, 2, 3, 4
```

**continue**: Saltar iteración
```python
for i in range(5):
    if i == 2:
        continue
    print(i)
# Salida: 0, 1, 3, 4
```

## Slide 8: Resumen y Mejores Prácticas
- ✓ For es mejor cuando sabes cuántas iteraciones
- ✓ For es más conciso que while
- ✓ Usa range() para números secuenciales
- ✓ Usa for directo para listas/strings
- ✓ Ciclos anidados para estructuras 2D
- ✗ No olvides la indentación
- ✗ No confundas range(n) que es 0 a n-1

**Próximo**: Combinando todo - condicionales, while, for
