# Expresiones, input() y Formato Profesional

## Objetivo

Aprender a:
1. Obtener datos del usuario con `input()`
2. Convertir tipos de datos
3. Hacer cálculos con variables
4. Mostrar resultados con formato profesional (f-strings)

---

## Entrada de Datos: input()

Hasta ahora escribíamos datos en el código. Pero necesitamos que el **usuario ingrese datos**.

### Syntax Básico

```python
variable = input("Escribe un mensaje para el usuario: ")
```

**Importante:** `input()` siempre devuelve **texto (str)**, incluso si escribes números.

```python
edad = input("¿Cuál es tu edad? ")
print(type(edad))  # <class 'str'>
print(edad + 10)   # ERROR: no puedes sumar texto + número
```

---

## Conversión de Tipos (Casting)

Necesitas convertir el texto a número:

```python
edad = input("¿Cuál es tu edad? ")
edad = int(edad)  # Convierte "25" → 25
print(edad + 10)  # Ahora: 35 (suma de números)
```

**Forma más elegante:**

```python
edad = int(input("¿Cuál es tu edad? "))
```

---

## Ejemplo Ingenieril: Calcular Área

Sin `input()`:
```python
ancho = 10
largo = 15
area = ancho * largo
print(area)  # 150
```

Con `input()`:
```python
ancho = float(input("Ancho del lote (m): "))
largo = float(input("Largo del lote (m): "))
area = ancho * largo
print(f"Área: {area:.2f} m²")
```

**Ejecución:**
```
Ancho del lote (m): 10
Largo del lote (m): 15
Área: 150.00 m²
```

---

## Conversiones Comunes

| input() devuelve | Convertir a | Ejemplo |
|---|---|---|
| `"25"` | int | `int("25")` → `25` |
| `"3.5"` | float | `float("3.5")` → `3.5` |
| `"nombre"` | str | Ya es str, no convierte |
| `"True"` | bool | `bool("True")` → `True` |

---

## Expresiones Útiles

Una **expresión** es una combinación de variables y operadores.

```python
# Expresión aritmética
area = ancho * largo

# Expresión con prioridad
costo_total = subtotal * (1 + 0.12)  # subtotal × 1.12

# Expresión booleana (resultado: True/False)
cumple = f_c >= 210
```

---

## Formato Profesional: f-strings

Los números sin formato se ven feos:

```python
precio = 3500.5
print(precio)  # 3500.5
```

Con f-strings:

```python
print(f"Precio: {precio:,.2f} Q")  # Precio: 3,500.50 Q
```

### Opciones de Formato

| Formato | Ejemplo | Resultado |
|---|---|---|
| `{x}` | `{3500.5}` | `3500.5` |
| `{x:.2f}` | `{3500.5:.2f}` | `3500.50` |
| `{x:,.2f}` | `{3500.5:,.2f}` | `3,500.50` |
| `{x:>10}` | `{25:>10}` | `        25` (alineado derecha) |
| `{x:<10}` | `{25:<10}` | `25        ` (alineado izquierda) |

---

## Ejemplo Completo: Presupuesto de un Lote

```python
# ====================================
# PRESUPUESTO DE LOTE
# ====================================

print("Ingresa los datos del lote:")
ancho = float(input("  Ancho (m): "))
largo = float(input("  Largo (m): "))
precio_m2 = float(input("  Precio por m² (Q): "))

# Cálculos
area = ancho * largo
costo_total = area * precio_m2

# Mostrar reporte
print("\n" + "=" * 50)
print("REPORTE DEL LOTE")
print("=" * 50)
print(f"Dimensiones: {ancho:.2f} m × {largo:.2f} m")
print(f"Área: {area:.2f} m²")
print(f"Precio por m²: Q {precio_m2:,.2f}")
print(f"COSTO TOTAL: Q {costo_total:,.2f}")
print("=" * 50)
```

**Ejecución:**
```
Ingresa los datos del lote:
  Ancho (m): 25.5
  Largo (m): 40.3
  Precio por m² (Q): 3500

==================================================
REPORTE DEL LOTE
==================================================
Dimensiones: 25.50 m × 40.30 m
Área: 1028.15 m²
Precio por m²: Q 3,500.00
COSTO TOTAL: Q 3,598,525.00
==================================================
```

---

## Uso de Variables en Strings

### Concatenación (antigua, no recomendada):
```python
nombre = "Edificio Central"
pisos = 5
print("Proyecto: " + nombre + ", pisos: " + str(pisos))
```

### f-strings (moderna, recomendada):
```python
nombre = "Edificio Central"
pisos = 5
print(f"Proyecto: {nombre}, pisos: {pisos}")
```

---

## Cálculos Comunes en Ingeniería Civil

### 1. Presupuesto
```python
cantidad = int(input("Cantidad de ladrillos: "))
precio_unitario = float(input("Precio unitario (Q): "))
total = cantidad * precio_unitario
print(f"Total: Q {total:,.2f}")
```

### 2. Área y Volumen
```python
largo = float(input("Largo (m): "))
ancho = float(input("Ancho (m): "))
alto = float(input("Alto (m): "))
area = largo * ancho
volumen = area * alto
print(f"Área: {area:.2f} m²")
print(f"Volumen: {volumen:.2f} m³")
```

### 3. Conversiones de Unidades
```python
pies = float(input("Pies: "))
metros = pies * 0.3048
print(f"{pies} pies = {metros:.4f} metros")
```

### 4. Factores de Seguridad
```python
carga = float(input("Carga actuante (kg): "))
capacidad = float(input("Capacidad (kg): "))
fs = capacidad / carga
print(f"Factor de seguridad: {fs:.2f}")
if fs >= 1.5:
    print("✓ SEGURO")
else:
    print("✗ NO SEGURO")
```

---

## Manejo de Errores (Introducción)

Si el usuario ingresa datos incorrectos:

```python
numero = int(input("Número: "))  # Si escribe "abc" → ERROR
```

Por ahora, **confiamos en que el usuario ingrese datos correctos**. Más adelante aprenderemos `try/except`.

---

## Resumen

- ✓ **input()** = obtener datos del usuario (siempre texto)
- ✓ **Conversión:** `int()`, `float()`, `str()` para cambiar tipos
- ✓ **f-strings:** formato profesional `{variable:.2f}`
- ✓ **Prioridad de operadores** igual a matemática
- ✓ Ahora puedes hacer programas **interactivos** con datos reales

---

## Próxima Clase

**Decisiones con if/else:**
- Si X es verdadero, haz A
- Si no, haz B

Ejemplo: "Si el concreto cumple norma, imprimir APROBADO. Si no, RECHAZADO."

