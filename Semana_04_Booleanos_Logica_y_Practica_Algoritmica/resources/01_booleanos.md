# Recurso: Tipo Booleano en Python

## Definición

El tipo `bool` tiene exactamente dos valores:

```python
True   # Verdadero (mayúscula inicial)
False  # Falso (mayúscula inicial)
```

## Crear Valores Booleanos

```python
# Directamente
bandera = True
resultado = False

# De comparaciones
es_mayor = 5 > 3          # True
es_igual = 5 == 5         # True
es_diferente = 5 != 3     # True

# Conversión
bool(1)      # True
bool(0)      # False
bool("")     # False (cadena vacía)
bool("hola") # True
```

## Operaciones con Booleanos

```python
# AND
True and True   # True
True and False  # False

# OR
True or False   # True
False or False  # False

# NOT
not True        # False
not False       # True
```

## Contexto Booleano

En Python, muchos valores se consideran "falsy" (falsos) o "truthy" (verdaderos):

**Falsy:** 0, "", [], None, False
**Truthy:** Cualquier otro valor

```python
if 0:           # False
    print("No se ejecuta")

if 1:           # True
    print("Se ejecuta")

if "":          # False
    print("No se ejecuta")

if "hola":      # True
    print("Se ejecuta")
```

