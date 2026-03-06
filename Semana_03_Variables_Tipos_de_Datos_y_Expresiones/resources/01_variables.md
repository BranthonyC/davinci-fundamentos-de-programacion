# Recurso: Variables en Python

## Definición

Una variable es un identificador que almacena un valor en memoria. En Python es muy simple:

```python
nombre = valor
```

## Reglas de Nombres

1. Comenzar con letra o _ (no número)
2. Contener letras, números, _ (no espacios o símbolos especiales)
3. Case-sensitive (edad ≠ Edad)
4. No ser palabras reservadas (if, for, while, class, def, etc.)

## Asignación

```python
x = 10           # Simple
a = b = c = 0    # Múltiple
x, y = 1, 2      # Desempaquetado
```

## Cambiar Valor

```python
edad = 20
edad = 21  # Ahora es 21
edad = edad + 1  # Ahora es 22
```

## Convenciones

- **PEP 8** (estándar Python): usar snake_case
- Nombres descriptivos: preferir `edad` sobre `e`
- Comentarios para variables complejas

