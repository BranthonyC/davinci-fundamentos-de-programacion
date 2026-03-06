# Clase B: Expresiones Aritméticas, Entrada/Salida y F-Strings

## Parte 1: Operadores Aritméticos

### Los 7 Operadores Básicos

```python
# 1. Suma
resultado = 5 + 3  # 8

# 2. Resta
resultado = 5 - 3  # 2

# 3. Multiplicación
resultado = 5 * 3  # 15

# 4. División (retorna float)
resultado = 5 / 2  # 2.5

# 5. División Entera (solo la parte entera)
resultado = 5 // 2  # 2

# 6. Módulo (residuo de la división)
resultado = 5 % 2   # 1

# 7. Potencia
resultado = 2 ** 3  # 8 (2 elevado a 3)
```

### Ejemplos Prácticos

```python
# Cálculo de área de un rectángulo
base = 5
altura = 3
area = base * altura  # 15

# Cálculo de cambio
precio = 50
pagado = 100
cambio = pagado - precio  # 50

# Conversión de temperatura
celsius = 25
fahrenheit = celsius * 9/5 + 32  # 77.0
```

---

## Parte 2: Precedencia de Operadores

**¿Cuál es el resultado?**

```python
resultado = 2 + 3 * 4
```

¿Es (2 + 3) * 4 = 20? ¿O es 2 + (3 * 4) = 14?

**Respuesta:** 14, porque la multiplicación tiene mayor precedencia.

### Orden de Precedencia (del mayor al menor)

```
1. ** (potencia)
2. *, /, //, % (multiplicación, división, módulo)
3. +, - (suma, resta)
```

### Ejemplos

```python
# Sin paréntesis (usa precedencia)
resultado = 2 + 3 * 4  # 14 (3*4 primero)
resultado = 10 - 2 * 3  # 4 (2*3 primero)
resultado = 2 ** 3 * 4  # 32 (2**3 primero = 8, luego 8*4)

# Con paréntesis (ignora precedencia)
resultado = (2 + 3) * 4  # 20
resultado = (10 - 2) * 3  # 24
```

### Paréntesis para Claridad

```python
# Confuso
resultado = 10 + 5 * 2 - 3 / 2

# Claro
resultado = 10 + (5 * 2) - (3 / 2)
resultado = (10 + (5 * 2)) - (3 / 2)
```

---

## Parte 3: Función `print()`

Ya la hemos usado, pero hay más:

### Print Básico

```python
print("Hola Mundo")
print(42)
print(3.14)
print(True)
```

### Print Múltiples Argumentos

```python
# Imprime separadas por espacio
print("Mi edad es", 25)  # Mi edad es 25

# Puedes especificar separador
print("A", "B", "C", sep="-")  # A-B-C

# Y terminador
print("Línea 1", end="")
print("Línea 2")
# Resultado: Línea 1Línea 2 (sin salto de línea)
```

---

## Parte 4: Función `input()`

Para obtener datos del usuario:

```python
nombre = input("¿Cuál es tu nombre? ")
# Usuario escribe: Juan
# nombre = "Juan"

edad = input("¿Cuál es tu edad? ")
# Usuario escribe: 25
# edad = "25" (es una CADENA, no un número)
```

### Importante: `input()` Retorna Cadena

```python
edad = input("Edad: ")  # Usuario escribe: 25
print(type(edad))       # <class 'str'>
print(edad + 1)         # ERROR: no se puede sumar cadena + número

# Solución: convertir
edad = int(input("Edad: "))
print(type(edad))       # <class 'int'>
print(edad + 1)         # Funciona
```

### Ejemplo Completo

```python
nombre = input("¿Tu nombre? ")
edad = int(input("¿Tu edad? "))
altura = float(input("¿Tu altura en metros? "))

print(nombre)       # Cadena
print(edad + 1)     # Número
print(altura * 100) # Decimal
```

---

## Parte 5: F-Strings (Formatted String Literals)

La forma moderna y elegante de formatear texto:

### Sintaxis

```python
nombre = "Juan"
edad = 25

# f-string (lo recomendado)
print(f"Mi nombre es {nombre} y tengo {edad} años")
# Resultado: Mi nombre es Juan y tengo 25 años
```

### Con Expresiones

```python
a = 5
b = 3

# Puedes hacer operaciones dentro de {}
print(f"5 + 3 = {a + b}")  # 5 + 3 = 8
print(f"5 * 3 = {a * b}")  # 5 * 3 = 15
print(f"5 / 3 = {a / b}")  # 5 / 3 = 1.6666666666666667
```

### Formateo de Números

```python
precio = 99.999999

# 2 decimales
print(f"Precio: ${precio:.2f}")  # Precio: $100.00

# Sin decimales
print(f"Cantidad: {100.7:.0f}")  # Cantidad: 101

# Alineación
print(f"|{nombre:>10}|")  # Alineado a la derecha
print(f"|{nombre:<10}|")  # Alineado a la izquierda
print(f"|{nombre:^10}|")  # Centrado
```

### Ejemplos Prácticos

```python
# Calculadora simple
num1 = 10
num2 = 3

print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2:.2f}")

# Información personal
nombre = "Ana"
edad = 30
ciudad = "Guatemala"

print(f"Hola, soy {nombre}")
print(f"Tengo {edad} años")
print(f"Soy de {ciudad}")
```

---

## Parte 6: Programa Completo Ejemplo

```python
# Programa: Calculadora de Índice de Masa Corporal (IMC)

print("=== Calculadora de IMC ===")
print()

# Obtener entrada
nombre = input("¿Tu nombre? ")
peso = float(input("¿Tu peso en kg? "))
altura = float(input("¿Tu altura en m? "))

print()

# Calcular IMC
imc = peso / (altura ** 2)

# Mostrar resultado con f-string
print(f"Hola {nombre}")
print(f"Tu IMC es: {imc:.2f}")

# Categoría
if imc < 18.5:
    categoria = "Bajo peso"
elif imc < 25:
    categoria = "Peso normal"
elif imc < 30:
    categoria = "Sobrepeso"
else:
    categoria = "Obesidad"

print(f"Categoría: {categoria}")
```

---

## Resumen de Nuevos Conceptos

| Concepto | Ejemplo |
|----------|---------|
| Operadores | `+`, `-`, `*`, `/`, `//`, `%`, `**` |
| Precedencia | `**` antes que `*/%` antes que `+-` |
| `input()` | `nombre = input("Nombre: ")` (retorna str) |
| `print()` | `print(f"Hola {nombre}")` |
| F-string | `f"Valor: {var:.2f}"` |
| Conversión | `int()`, `float()`, `str()` |

