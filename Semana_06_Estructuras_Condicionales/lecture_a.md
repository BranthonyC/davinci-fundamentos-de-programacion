# Estructuras Condicionales: if/elif/else

## En Python

```python
if condicion:
    # Si verdadero
elif otra_condicion:
    # Si falso pero esta es verdadera
else:
    # Si todas falsas
```

---

## Ejemplo: Clasificador de Concreto

```python
f_c = float(input("f'c (kg/cm²): "))

if f_c < 175:
    print("No recomendado")
elif f_c < 210:
    print("Estándar")
elif f_c < 280:
    print("Intermedio")
else:
    print("Alto")
```

---

## Indentación: CRÍTICA

```python
# CORRECTO
if x > 10:
    print("Mayor")
else:
    print("Menor")

# INCORRECTO
if x > 10:
print("Mayor")  # SIN SANGRÍA → ERROR
```

