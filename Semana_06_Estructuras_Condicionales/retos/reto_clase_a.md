# Reto Clase A - Semana 6 - Clasificador de Edades

## Tiempo estimado: 25 minutos
## Herramienta recomendada: Thonny, Python Tutor

## Descripción

Dada una edad, clasificar en: bebé (0-2), niño (3-12), adolescente (13-17), 
adulto (18-64), senior (65+).

Aprenderemos if/elif/else anidado.

## Solución Esperada

```python
edad = int(input("¿Cuántos años tienes? "))

if edad <= 2:
    categoria = "Bebé"
elif edad <= 12:
    categoria = "Niño"
elif edad <= 17:
    categoria = "Adolescente"
elif edad <= 64:
    categoria = "Adulto"
else:
    categoria = "Senior"

print(f"Clasificación: {categoria}")
```

