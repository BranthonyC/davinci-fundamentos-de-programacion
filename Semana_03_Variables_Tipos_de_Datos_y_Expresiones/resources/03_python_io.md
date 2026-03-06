# Recurso: Entrada/Salida en Python

## Función print() - Salida

Envía datos a la pantalla.

```python
print("Hola Mundo")
print(42)
print(3.14)
print(True)

# Múltiples argumentos
print("A", "B", "C")  # A B C

# Parámetro sep (separador)
print("A", "B", "C", sep="-")  # A-B-C

# Parámetro end (terminador)
print("X", end="")  # Sin salto de línea
print("Y")         # XY
```

## Función input() - Entrada

Lee texto del usuario.

```python
nombre = input("¿Tu nombre? ")
# Usuario escribe: Juan
# nombre = "Juan" (CADENA)

# IMPORTANTE: input() SIEMPRE retorna cadena
edad = input("¿Edad? ")
print(type(edad))  # <class 'str'>

# Si necesitas número, convertir
edad = int(input("¿Edad? "))
peso = float(input("¿Peso? "))
```

## F-Strings (Formateo Moderno)

Sintaxis con f"..." permite interpolar variables.

```python
nombre = "Juan"
edad = 25

print(f"Hola {nombre}, tienes {edad} años")
# Hola Juan, tienes 25 años
```

### Con Expresiones

```python
a = 5
b = 3

print(f"5 + 3 = {a + b}")  # 5 + 3 = 8
print(f"Área: {5 * 3}")    # Área: 15
```

### Formateo de Números

```python
precio = 99.999

# 2 decimales
f"{precio:.2f}"    # 100.00

# Sin decimales
f"{100.7:.0f}"     # 101

# Alineación (10 caracteres)
f"|{nombre:>10}|"  # Derecha
f"|{nombre:<10}|"  # Izquierda
f"|{nombre:^10}|"  # Centro
```

## Ejemplo Completo

```python
nombre = input("¿Nombre? ")
edad = int(input("¿Edad? "))
altura = float(input("¿Altura (m)? "))

imc = peso / (altura ** 2)

print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"IMC: {imc:.2f}")
```

