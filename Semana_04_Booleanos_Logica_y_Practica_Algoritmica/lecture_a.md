# Booleanos y Lógica: Las Decisiones del Ingeniero

## Objetivo

Entender cómo Python **verifica condiciones** (verdadero/falso) para tomar decisiones.

---

## Booleano: Verdadero o Falso

Un booleano (`bool`) es un tipo de dato con solo **dos valores posibles:**

```python
True   # Verdadero
False  # Falso
```

**En ingeniería, siempre hay verificaciones:**
- ¿Cumple la norma? SÍ/NO
- ¿Aguanta la carga? SÍ/NO
- ¿Es seguro? SÍ/NO
- ¿Pasa la inspección? SÍ/NO

---

## Operadores de Comparación

Estos devuelven `True` o `False`:

| Operador | Significado | Ejemplo | Resultado |
|---|---|---|---|
| `==` | Igual a | `10 == 10` | `True` |
| `!=` | No igual a | `10 != 5` | `True` |
| `>` | Mayor que | `10 > 5` | `True` |
| `<` | Menor que | `10 < 5` | `False` |
| `>=` | Mayor o igual | `10 >= 10` | `True` |
| `<=` | Menor o igual | `5 <= 10` | `True` |

---

## Ejemplo Ingenieril: Verificar Concreto

```python
f_c_medido = 215  # kg/cm²
f_c_minimo = 210  # kg/cm²

cumple = f_c_medido >= f_c_minimo
print(cumple)  # True

if cumple:
    print("APROBADO")
else:
    print("RECHAZADO")
```

---

## Operadores Lógicos: AND, OR, NOT

Permiten **combinar condiciones**:

### 1. AND (y) - AMBAS deben ser verdaderas

```python
edad = 30
experiencia = 5

# Ambas condiciones deben cumplirse
puede_firmar_planos = (edad >= 25) and (experiencia >= 3)
# True and True = True
```

**Aplicación ingenieril:**
```python
carga_ok = carga_actuante <= capacidad
factor_ok = factor_seguridad >= 1.5

es_seguro = carga_ok and factor_ok
```

### 2. OR (o) - AL MENOS UNA debe ser verdadera

```python
# Si el concreto es de 210 O 280, es aceptable
f_c = 280
aceptable = (f_c == 210) or (f_c == 280)
# False or True = True
```

### 3. NOT (no) - Invierte la condición

```python
aprobado = True
rechazado = not aprobado  # False
```

---

## Tabla de Verdad

| A | B | A and B | A or B | not A |
|---|---|---------|--------|-------|
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |

---

## Ejemplo Completo: Inspector de Columna

```python
# Datos
carga_actuante = 50000      # kg
capacidad_columna = 75000   # kg
factor_seguridad_min = 1.5
diametro = 0.35             # metros
f_c = 210                   # kg/cm²

# Cálculos
factor_real = capacidad_columna / carga_actuante
area_minima_requerida = 250  # cm² (ejemplo)

# Verificaciones
carga_ok = carga_actuante <= capacidad_columna
factor_ok = factor_real >= factor_seguridad_min
diametro_ok = diametro >= 0.30
resistencia_ok = f_c >= 210

# Decisión global
es_seguro = carga_ok and factor_ok and diametro_ok and resistencia_ok

# Mostrar resultados
print(f"Carga OK: {carga_ok}")
print(f"Factor OK: {factor_ok} ({factor_real:.2f} >= {factor_seguridad_min})")
print(f"Diámetro OK: {diametro_ok}")
print(f"Resistencia OK: {resistencia_ok}")
print(f"\nRESULTADO: {'✓ SEGURO' if es_seguro else '✗ NO SEGURO'}")
```

---

## Expresiones Booleanas Complejas

```python
# Verificar si un lote es apto para construcción
precio_m2 = 3500
area = 500
pendiente = 8  # porcentaje

# Criterios
precio_razonable = precio_m2 <= 5000
area_suficiente = area >= 400
pendiente_aceptable = pendiente <= 15

# Resultado
es_apto = (precio_razonable and area_suficiente) and pendiente_aceptable

if es_apto:
    print("Lote apto para construcción")
else:
    print("Lote no recomendado")
```

---

## Prioridad de Operadores Lógicos

```
1. Paréntesis ( )
2. not
3. and
4. or
```

**Ejemplo:**
```python
a = True
b = True
c = False

a and b or c  # ¿(a and b) or c?
# (True and True) or False
# True or False
# True
```

---

## Tipos de Verificaciones en Ingeniería

### 1. Verificación de Normas
```python
f_c >= 210  # Concreto mínimo
```

### 2. Verificación de Seguridad
```python
factor_seguridad >= 1.5 and carga <= capacidad
```

### 3. Verificación de Compatibilidad
```python
tipo_suelo == "Arena" or tipo_suelo == "Grava"
```

### 4. Verificación Combinada
```python
cumple_norma and es_seguro and precio_aceptable
```

---

## Resumen

- ✓ **bool** = True o False
- ✓ **Comparadores:** `==`, `!=`, `>`, `<`, `>=`, `<=`
- ✓ **Lógicos:** `and`, `or`, `not`
- ✓ Combinan condiciones para **decisiones complejas**
- ✓ Esencial para verificaciones en ingeniería

---

## Próxima Clase

Usaremos booleanos con `if/elif/else` para tomar **decisiones en el código**.

