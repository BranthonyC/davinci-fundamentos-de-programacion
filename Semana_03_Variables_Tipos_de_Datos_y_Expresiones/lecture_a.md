# Clase A: Variables, Tipos de Datos y Asignación

## ¿Qué es una Variable?

Una **variable** es un espacio en la memoria de la computadora donde guardas información que tu programa puede usar y cambiar.

**Analogía:** Una caja etiquetada donde guardas algo. Puedes abrir la caja, mirar lo que hay, cambiarlo por otra cosa, etc.

```
┌─────────────────┐
│ Variable: edad  │
│ Valor: 25       │
└─────────────────┘
```

---

## Nombres de Variables

### Reglas en Python

1. **Pueden contener:** letras, números, guiones bajos (_)
2. **Deben comenzar con:** letra o guion bajo (_)
3. **NO pueden comenzar con:** número
4. **NO pueden ser:** palabras reservadas (if, for, while, etc.)
5. **Case-sensitive:** `edad` es diferente de `Edad`

### Ejemplos Válidos

```python
nombre = "Juan"
edad = 25
_privado = 100
salario2023 = 2500
mi_nombre_completo = "Juan García"
```

### Ejemplos Inválidos

```python
2edad = 25          # ERROR: comienza con número
edad-persona = 25   # ERROR: contiene guion regular
mi edad = 25        # ERROR: contiene espacio
if = 10             # ERROR: palabra reservada
```

---

## Asignación de Valores

El operador `=` **asigna** un valor a una variable.

```python
variable = valor
```

**Lee de derecha a izquierda:** "El valor de la derecha se asigna a la variable de la izquierda"

### Ejemplos

```python
x = 5           # x ahora contiene 5
nombre = "Ana"  # nombre contiene el texto "Ana"
pi = 3.14159    # pi contiene un número decimal
activo = True   # activo contiene un booleano
```

### Asignación Múltiple

```python
a = b = c = 0    # Los tres contienen 0

x, y, z = 1, 2, 3  # x=1, y=2, z=3

nombre, edad = "Carlos", 30  # nombre="Carlos", edad=30
```

---

## Tipos de Datos Básicos en Python

### 1. Enteros (int)

Números sin decimales, positivos o negativos.

```python
edad = 25
temperatura = -5
cantidad = 0
año = 2026

# Puedes verificar el tipo
type(edad)  # <class 'int'>
```

### 2. Números Decimales (float)

Números con punto decimal.

```python
altura = 1.75
pi = 3.14159
precio = 99.99
temperatura = -2.5

type(altura)  # <class 'float'>
```

**Nota:** Python usa punto (.) para decimales, no coma.

### 3. Cadenas de Texto (str)

Texto entre comillas simples o dobles.

```python
nombre = "Juan"
apellido = 'García'
mensaje = "Hola Mundo"
vacio = ""  # cadena vacía

type(nombre)  # <class 'str'>
```

### 4. Booleanos (bool)

Verdadero o Falso.

```python
verdadero = True
falso = False
estoy_activo = True

type(verdadero)  # <class 'bool'>
```

---

## La Función `type()`

Para saber qué tipo de dato es una variable:

```python
x = 10
type(x)  # <class 'int'>

y = 3.14
type(y)  # <class 'float'>

nombre = "Ana"
type(nombre)  # <class 'str'>

bandera = True
type(bandera)  # <class 'bool'>
```

---

## Conversión de Tipos

Puedes convertir un tipo a otro:

```python
# Cadena a Entero
texto = "25"
numero = int(texto)  # numero es 25 (número)

# Entero a Cadena
numero = 42
texto = str(numero)  # texto es "42" (cadena)

# Cadena a Decimal
texto = "3.14"
decimal = float(texto)  # decimal es 3.14

# Booleano a Entero
verdad = True
numero = int(verdad)  # numero es 1
falso = False
numero = int(falso)   # numero es 0
```

---

## Cambiar el Valor de una Variable

Las variables NO son constantes. Puedes cambiar su valor:

```python
edad = 20
print(edad)  # Imprime: 20

edad = 21
print(edad)  # Imprime: 21

edad = edad + 1  # El lado derecho se calcula primero
print(edad)  # Imprime: 22
```

---

## Operaciones con Variables

### Con Números

```python
a = 10
b = 3

suma = a + b        # 13
resta = a - b       # 7
multiplicacion = a * b  # 30
division = a / b    # 3.333...
division_entera = a // b  # 3 (sin decimales)
modulo = a % b      # 1 (residuo)
potencia = a ** b   # 1000 (10 elevado a 3)
```

### Con Cadenas

```python
nombre = "Juan"
apellido = "García"

nombre_completo = nombre + " " + apellido
# Resultado: "Juan García"

saludo = "Hola " * 3
# Resultado: "Hola Hola Hola "
```

---

## Buenas Prácticas

1. **Nombres significativos**
   ```python
   # Bueno
   edad = 25
   precio_producto = 99.99
   
   # Malo
   e = 25
   pp = 99.99
   ```

2. **Coherencia en nomenclatura**
   ```python
   # Snake_case (recomendado en Python)
   mi_edad = 25
   nombre_completo = "Juan García"
   
   # camelCase (usado en otros lenguajes)
   miEdad = 25
   nombreCompleto = "Juan García"
   ```

3. **Un propósito por variable**
   ```python
   # Bueno - cada variable tiene un propósito
   base = 5
   altura = 10
   area = base * altura
   
   # Confuso - variable con múltiples significados
   x = 5  # ¿qué es x?
   ```

---

## Próxima Clase B

- Expresiones aritméticas complejas
- Operador de precedencia
- Entrada/Salida de datos con `input()` y `print()`
- f-strings para formateo

