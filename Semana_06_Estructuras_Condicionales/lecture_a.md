# Clase A: Estructuras Condicionales - if, elif, else

## ¿Qué es un Condicional?

Un condicional es una estructura que permite que tu programa tome decisiones basadas en condiciones.

**Analogía:** Un semáforo

```
SI el semáforo está en rojo
  ENTONCES detente
SINO SI está en amarillo
  ENTONCES prepárate
SINO
  ENTONCES avanza
```

---

## Estructura if

### Sintaxis

```python
if condición:
    # instrucciones si es verdadero
    # (deben estar indentadas)
```

### Ejemplo

```python
edad = 18

if edad >= 18:
    print("Eres mayor de edad")

print("Fin del programa")  # Esto siempre se ejecuta
```

---

## Estructura if-else

### Sintaxis

```python
if condición:
    # instrucciones si es verdadero
else:
    # instrucciones si es falso
```

### Ejemplo

```python
edad = 15

if edad >= 18:
    print("Puedes votar")
else:
    print("Aún no puedes votar")
```

---

## Estructura if-elif-else

### Sintaxis

```python
if condición1:
    # instrucciones si condición1 es verdadera
elif condición2:
    # instrucciones si condición2 es verdadera
elif condición3:
    # instrucciones si condición3 es verdadera
else:
    # instrucciones si ninguna es verdadera
```

### Ejemplo: Categoría de Edad

```python
edad = 25

if edad < 13:
    categoria = "Niño"
elif edad < 18:
    categoria = "Adolescente"
elif edad < 65:
    categoria = "Adulto"
else:
    categoria = "Adulto mayor"

print(f"Categoría: {categoria}")
```

---

## Condicionales Anidados

Puedes poner un if dentro de otro if.

```python
edad = 25
tiene_licencia = True

if edad >= 18:
    if tiene_licencia:
        print("Puedes conducir")
    else:
        print("Debes obtener licencia")
else:
    print("Eres muy joven")
```

**Mejor práctica:** Usa `and` en lugar de anidar

```python
edad = 25
tiene_licencia = True

if (edad >= 18) and tiene_licencia:
    print("Puedes conducir")
```

---

## Errores Comunes

### Error 1: Olvidar dos puntos

```python
# ERROR
if edad >= 18
    print("Mayor de edad")

# CORRECTO
if edad >= 18:
    print("Mayor de edad")
```

### Error 2: Indentación

```python
# ERROR
if edad >= 18:
print("Mayor de edad")  # No indentado

# CORRECTO
if edad >= 18:
    print("Mayor de edad")  # Indentado
```

### Error 3: Confundir = con ==

```python
# ERROR
if edad = 18:  # Asignación, no comparación
    print("Tienes 18")

# CORRECTO
if edad == 18:  # Comparación
    print("Tienes 18")
```

---

## Resumen

| Estructura | Cuándo usar |
|-----------|----------|
| if | Una sola decisión |
| if-else | Dos opciones |
| if-elif-else | Múltiples opciones |

