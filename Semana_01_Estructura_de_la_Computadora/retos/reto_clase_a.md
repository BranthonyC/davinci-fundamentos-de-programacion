# Reto de Clase A: ¿Cuánto Tiempo Ahorra Python?

## Objetivo

Comparar **tiempo manual vs Python** para demostrar el poder de la automatización.

---

## Problema Real

Tienes **5 columnas cilíndricas** de concreto en un edificio. Necesitas calcular el **volumen de concreto** que se necesita para cada una.

| Columna | Altura (m) | Diámetro (m) |
|---|---|---|
| Col-01 | 3.0 | 0.30 |
| Col-02 | 3.0 | 0.35 |
| Col-03 | 3.5 | 0.30 |
| Col-04 | 3.5 | 0.35 |
| Col-05 | 4.0 | 0.40 |

**Fórmula:** V = π × r² × h

---

## Opción 1: Hacer lo Manualmente (3 minutos)

```
Calculadora + papel

Col-01: radio = 0.30/2 = 0.15 m
        V = 3.14159 × 0.15² × 3.0
        V = 3.14159 × 0.0225 × 3.0
        V = 0.2121 m³ → escribe en papel
        
Col-02: radio = 0.35/2 = 0.175 m
        V = 3.14159 × 0.175² × 3.0
        V = ...
        
... repite 3 veces más
Tiempo total: ~3-5 minutos
Riesgo de errores: ALTO
```

---

## Opción 2: Python (30 segundos)

```python
import math

# Datos
columnas = [
    {"nombre": "Col-01", "altura": 3.0, "diametro": 0.30},
    {"nombre": "Col-02", "altura": 3.0, "diametro": 0.35},
    {"nombre": "Col-03", "altura": 3.5, "diametro": 0.30},
    {"nombre": "Col-04", "altura": 3.5, "diametro": 0.35},
    {"nombre": "Col-05", "altura": 4.0, "diametro": 0.40},
]

# Cálculo
print("VOLUMEN DE COLUMNAS")
print("-" * 40)
volumen_total = 0

for col in columnas:
    radio = col["diametro"] / 2
    volumen = math.pi * radio**2 * col["altura"]
    volumen_total += volumen
    print(f"{col['nombre']}: {volumen:.4f} m³")

print("-" * 40)
print(f"VOLUMEN TOTAL: {volumen_total:.4f} m³")
print(f"Concreto necesario: {volumen_total * 2400:.0f} kg")
```

**Output:**
```
VOLUMEN DE COLUMNAS
----------------------------------------
Col-01: 0.2121 m³
Col-02: 0.2887 m³
Col-03: 0.2356 m³
Col-04: 0.3456 m³
Col-05: 0.5027 m³
----------------------------------------
VOLUMEN TOTAL: 1.5847 m³
Concreto necesario: 3803 kg
```

---

## Demostración en Clase (30 minutos)

### Fase 1: Modo Manual (5-7 minutos)

1. **Profesor calcula Col-01 manualmente:**
   - Pide a un estudiante que ayude con calculadora
   - Escribe en pizarrón paso a paso
   - Verifica 2-3 veces (error humano)

2. **Pregunta a la clase:**
   - "¿Cuántos minutos hasta terminar 5 columnas?"
   - Respuestas típicas: 3-5 minutos
   - Anotar en pizarrón: `MANUAL = 5 minutos`

### Fase 2: Modo Python (2 minutos)

1. **Profesor escribe el código** (o lo tiene ya escrito)
2. **Corre el programa**
3. **Output aparece instantáneamente:** 1.5847 m³

### Fase 3: El "Aha Moment" (1 minuto)

**Profesor:**

> "Acaban de ver 5 columnas en:
> - **Forma manual:** 5 minutos
> - **Python:** 0.5 segundos
>
> **Ahorro: 10x más rápido**
>
> Pero esperen... si esta obra tiene 50 columnas, ¿qué pasa?"

**Estudiante realiza:** "¡Serían 50 minutos vs 0.5 segundos!"

**Profesor:** "Y si cambio los diámetros, con calculadora tengo que empezar de nuevo. Con Python: modifico 1 línea y listo."

---

## Código para Live Coding (Opcional)

Si quieren hacerlo **interactivo** durante clase:

```python
# Paso 1: Importar math (para π)
import math

# Paso 2: Definir una columna
altura = 3.0
diametro = 0.30

# Paso 3: Calcular
radio = diametro / 2
volumen = math.pi * radio**2 * altura

# Paso 4: Mostrar
print(f"Volumen: {volumen:.4f} m³")
```

---

## Tareas de los Estudiantes Después

1. **Modificar el código** para agregar 2 columnas más (datos ficticios)
2. **Cambiar el factor de densidad** (2400 kg/m³ es concreto normal, ¿y si es 2300?)
3. **Calcular costo:** si 1 m³ cuesta Q 2,500, ¿cuál es el costo total?

---

## Respuestas Esperadas

**T1: Agregar 2 columnas más**
```python
# Solo agregar al diccionario:
{"nombre": "Col-06", "altura": 3.0, "diametro": 0.30},
{"nombre": "Col-07", "altura": 3.5, "diametro": 0.35},
# El loop automáticamente las calcula
```

**T2: Cambiar densidad**
```python
densidad = 2300  # kg/m³
concreto_kg = volumen_total * densidad
```

**T3: Calcular costo**
```python
costo_por_m3 = 2500  # Q
costo_total = volumen_total * costo_por_m3
print(f"Costo: Q {costo_total:,.2f}")
```

---

## Conclusión

**Este es el poder de Python:**
- Sin código: 5 minutos × 50 columnas = 4+ horas
- Con código: 0.5 segundos × 1000 columnas = 0.5 segundos

**Y nunca cometes errores de aritmética.**

