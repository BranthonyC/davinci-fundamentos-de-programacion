# Recurso: Operadores de Comparación y Lógicos

## Operadores de Comparación

| Operador | Nombre | Ejemplo | Resultado |
|----------|--------|---------|-----------|
| == | Igual a | 5 == 5 | True |
| != | No igual | 5 != 3 | True |
| < | Menor que | 5 < 10 | True |
| > | Mayor que | 5 > 3 | True |
| <= | Menor o igual | 5 <= 5 | True |
| >= | Mayor o igual | 5 >= 3 | True |

## Operadores Lógicos

### AND (Y)

Retorna True si AMBAS expresiones son verdaderas.

```
True  and True  = True
True  and False = False
False and True  = False
False and False = False
```

### OR (O)

Retorna True si AL MENOS una expresión es verdadera.

```
True  or True  = True
True  or False = True
False or True  = True
False or False = False
```

### NOT (NO)

Invierte el valor booleano.

```
not True  = False
not False = True
```

## Precedencia

1. Comparación (<, >, ==, !=, <=, >=)
2. not
3. and
4. or

## Ejemplos

```python
# Comparación simple
x = 10
if x > 5:
    print("x es mayor que 5")

# Múltiples comparaciones con AND
edad = 25
if (edad >= 18) and (edad < 65):
    print("En edad laboral")

# Con OR
rol = "admin"
if (rol == "admin") or (rol == "moderador"):
    print("Tiene permisos")

# Con NOT
activo = False
if not activo:
    print("Usuario inactivo")

# Combinado
usuario_valido = (edad >= 18) and (tiene_documento) and not (esta_baneado)
```

