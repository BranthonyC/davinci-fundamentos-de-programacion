# Clase A: Booleanos, Operadores de Comparación y Lógica

## Tipo Booleano

En Python, el tipo `bool` tiene exactamente dos valores:

```python
verdadero = True
falso = False
```

**Nota:** True y False son palabras reservadas con mayúsculas iniciales.

---

## Operadores de Comparación

Comparan dos valores y retornan un booleano.

### Los 6 Operadores

```python
# 1. Igual a
5 == 5       # True
5 == 3       # False

# 2. No igual a
5 != 3       # True
5 != 5       # False

# 3. Menor que
5 < 10       # True
5 < 3        # False

# 4. Mayor que
5 > 3        # True
5 > 10       # False

# 5. Menor o igual a
5 <= 5       # True
5 <= 3       # False

# 6. Mayor o igual a
5 >= 3       # True
5 >= 10      # False
```

### Advertencia: == vs =

```python
# = (asignación): guarda un valor
x = 5

# == (comparación): compara valores
if x == 5:
    print("x es igual a 5")

# Confundir es un ERROR muy común
```

---

## Operadores Lógicos

Combinan expresiones booleanas.

### AND (Y)

Retorna True si AMBAS son verdaderas.

```python
# Tabla de verdad
True and True    # True
True and False   # False
False and True   # False
False and False  # False

# Ejemplo práctica
edad = 20
tiene_licencia = True

puede_conducir = (edad >= 18) and tiene_licencia
# True and True = True
```

### OR (O)

Retorna True si AL MENOS una es verdadera.

```python
# Tabla de verdad
True or True     # True
True or False    # True
False or True    # True
False or False   # False

# Ejemplo
es_estudiante = True
es_jubilado = False

paga_menos = es_estudiante or es_jubilado
# True or False = True
```

### NOT (NO)

Invierte el valor.

```python
not True   # False
not False  # True

# Ejemplo
es_fin_semana = False
es_laboral = not es_fin_semana
# not False = True
```

---

## Precedencia: Comparación y Lógica

```
1. Comparación (<, >, ==, !=, etc.)
2. not
3. and
4. or
```

### Ejemplos

```python
# 5 > 3 and 2 < 4
True and True  # True

# not 5 == 3 or 2 > 1
not False or True  # True or True = True

# (5 > 3) and (2 < 4) or (1 == 1)
True and True or True  # True
```

---

## Expresiones Booleanas en Condicionales

```python
edad = 25

# Expresión booleana simple
if edad >= 18:
    print("Eres mayor de edad")

# Expresión booleana compuesta
if edad >= 18 and edad < 65:
    print("Estás en edad laboral")

# Con NOT
if not (edad < 18):
    print("No eres menor de edad")
```

---

## Ejercicios de Lógica

### Ejercicio 1: Acceso a Discoteca

```python
edad = 21
tiene_id = True

puede_entrar = (edad >= 18) and tiene_id

if puede_entrar:
    print("Bienvenido a la discoteca")
else:
    print("No puedes entrar")
```

### Ejercicio 2: Acceso a Oferta

```python
# Descuento si es estudiante O es jubilado
es_estudiante = True
es_jubilado = False

tiene_descuento = es_estudiante or es_jubilado

if tiene_descuento:
    print("Tienes 20% de descuento")
```

### Ejercicio 3: Contraseña Válida

```python
contraseña = "MiPass123"

# Válida si tiene más de 8 caracteres Y contiene números
tiene_largo = len(contraseña) > 8
tiene_numero = any(c.isdigit() for c in contraseña)

es_valida = tiene_largo and tiene_numero

print(f"Contraseña válida: {es_valida}")
```

---

## Resumen

| Concepto | Símbolo | Ejemplo |
|----------|---------|---------|
| Igual | == | 5 == 5 |
| No igual | != | 5 != 3 |
| Menor | < | 5 < 10 |
| Mayor | > | 5 > 3 |
| Menor o igual | <= | 5 <= 5 |
| Mayor o igual | >= | 5 >= 3 |
| Y | and | True and False |
| O | or | True or False |
| No | not | not False |

