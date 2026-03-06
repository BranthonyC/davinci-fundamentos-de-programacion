# Recurso: Tipos de Datos en Python

## Tipo int (Enteros)

Números sin decimales, positivos o negativos.

```python
edad = 25
temperatura = -10
cantidad = 0
año = 2026

# Operaciones
suma = 5 + 3           # 8
resta = 10 - 4         # 6
multi = 3 * 7          # 21
potencia = 2 ** 10     # 1024
modulo = 17 % 5        # 2
```

## Tipo float (Decimales)

Números con punto decimal.

```python
altura = 1.75
pi = 3.14159
precio = 99.99
temperatura = -2.5

# Importante: Python usa PUNTO, no coma
# 3,14 (incorrecto)
# 3.14 (correcto)
```

## Tipo str (Cadenas)

Texto entre comillas.

```python
nombre = "Juan"
apellido = 'García'
vacio = ""
multilinea = """Línea 1
Línea 2
Línea 3"""

# Operaciones
concatenacion = "Hola" + " " + "Mundo"
repeticion = "Ha" * 3  # "HaHaHa"
```

## Tipo bool (Booleanos)

Verdadero o Falso (palabras reservadas).

```python
verdadero = True
falso = False
estoy_aqui = True

# Usados en condiciones y lógica
```

## Función type()

Para verificar tipo de dato:

```python
type(25)        # <class 'int'>
type(3.14)      # <class 'float'>
type("hola")    # <class 'str'>
type(True)      # <class 'bool'>
```

## Conversión de Tipos

```python
int("42")           # 42
float("3.14")       # 3.14
str(100)            # "100"
int(3.99)           # 3 (trunca, no redondea)
bool(1)             # True
bool(0)             # False
```

## Comparación de Tipos

| Tipo | Ejemplo | Uso |
|------|---------|-----|
| int | 42 | Cantidad, edad, año |
| float | 3.14 | Medidas, precios, promedios |
| str | "Juan" | Nombres, mensajes, texto |
| bool | True | Condiciones, banderas |

