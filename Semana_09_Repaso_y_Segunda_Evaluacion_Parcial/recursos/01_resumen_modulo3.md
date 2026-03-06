# Resumen del Módulo III: Conceptos Fundamentales

## Descripción General
El Módulo III cubre los conceptos fundamentales que forman la base de la programación. Estos son los bloques de construcción sobre los que se basan todas las aplicaciones.

## 1. Variables y Asignación

### ¿Qué es una Variable?
Una variable es un nombre que representa una ubicación en memoria que almacena un valor.

### Declaración y Asignación
```python
nombre = "Carlos"      # Asignar un string
edad = 20              # Asignar un int
altura = 1.75          # Asignar un float
estudiante = True      # Asignar un bool
```

### Reglas para Nombres de Variables
- Comienza con letra o guion bajo (_)
- Contiene letras, números y guiones bajos
- Python es sensible a mayúsculas (nombre != Nombre)
- Usa nombres descriptivos

## 2. Tipos de Datos Primitivos

| Tipo | Descripción | Ejemplos |
|------|-------------|----------|
| int | Números enteros | 42, -5, 0 |
| float | Números decimales | 3.14, -2.5, 0.0 |
| str | Texto/cadenas | "Hola", 'Python' |
| bool | Verdadero/Falso | True, False |

### Conversión de Tipos
```python
numero_texto = "123"
numero = int(numero_texto)      # "123" → 123

precio = 19
precio_decimal = float(precio)   # 19 → 19.0

valor = 42
texto = str(valor)               # 42 → "42"
```

## 3. Operadores Aritméticos

| Operador | Nombre | Ejemplo | Resultado |
|----------|--------|---------|-----------|
| + | Suma | 5 + 3 | 8 |
| - | Resta | 5 - 3 | 2 |
| * | Multiplicación | 5 * 3 | 15 |
| / | División | 5 / 2 | 2.5 |
| // | División entera | 5 // 2 | 2 |
| % | Módulo | 5 % 2 | 1 |
| ** | Potencia | 2 ** 3 | 8 |

### Precedencia de Operadores
1. ** (potencia)
2. *, /, //, % (izquierda a derecha)
3. +, - (izquierda a derecha)

```python
# Ejemplos de precedencia
resultado = 2 + 3 * 4       # 14, no 20
resultado = (2 + 3) * 4     # 20
resultado = 10 - 3 - 2      # 5 (izquierda a derecha)
```

## 4. Operadores de Comparación

| Operador | Significado | Ejemplo | Resultado |
|----------|-------------|---------|-----------|
| == | Igual a | 5 == 5 | True |
| != | No igual a | 5 != 3 | True |
| < | Menor que | 3 < 5 | True |
| > | Mayor que | 5 > 3 | True |
| <= | Menor o igual | 5 <= 5 | True |
| >= | Mayor o igual | 5 >= 3 | True |

## 5. Operadores Lógicos

### AND (y)
```python
edad = 25
tiene_licencia = True

puede_conducir = edad >= 18 and tiene_licencia
# True (ambas condiciones son verdaderas)
```

### OR (o)
```python
es_estudiante = True
es_jubilado = False

tiene_descuento = es_estudiante or es_jubilado
# True (al menos una condición es verdadera)
```

### NOT (no)
```python
lluvia = True
puedo_salir = not lluvia
# False (niega la condición)
```

## 6. Condicionales (if, elif, else)

### Estructura Básica
```python
if condición:
    # código si es verdadera
else:
    # código si es falsa
```

### Con Múltiples Caminos
```python
if condición1:
    # primer camino
elif condición2:
    # segundo camino
elif condición3:
    # tercer camino
else:
    # camino por defecto
```

## 7. Bucles

### Bucle While
Repite mientras una condición sea verdadera.
```python
contador = 0
while contador < 5:
    print(contador)
    contador = contador + 1
```

### Bucle For
Repite para cada elemento en una secuencia.
```python
for i in range(5):      # i = 0, 1, 2, 3, 4
    print(i)

for letra in "Hola":    # letra = 'H', 'o', 'l', 'a'
    print(letra)
```

### Control de Flujo
- `break`: sale del bucle
- `continue`: salta a la siguiente iteración
- `pass`: no hace nada

## 8. Input y Output

### Entrada (input)
```python
# input() siempre devuelve un string
nombre = input("¿Cuál es tu nombre? ")

# Convertir a número
edad = int(input("¿Cuántos años tienes? "))
altura = float(input("¿Cuál es tu altura? "))
```

### Salida (print)
```python
# Concatenación
print("Hola " + nombre)

# f-strings
print(f"Tienes {edad} años")

# Múltiples argumentos
print("Edad:", edad, "Altura:", altura)
```

## Preguntas de Repaso

1. ¿Cuál es la diferencia entre una variable y una constante?
2. ¿Qué tipo de dato usa Python para True y False?
3. ¿Cuál es el resultado de 10 // 3?
4. ¿Cuándo usarías `while` en lugar de `for`?
5. ¿Qué hace `break` en un bucle?

