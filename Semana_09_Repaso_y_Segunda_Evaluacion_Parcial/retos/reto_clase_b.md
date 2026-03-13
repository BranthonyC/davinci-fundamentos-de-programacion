# Retos Clase B - Semana 09: Detección de Errores en Cálculos

## Instrucciones

Hay **5 programas con ERRORES**. Tu trabajo:
1. **Identifica el error** (línea exacta)
2. **Explica qué está mal**
3. **Escribe la corrección**
4. **Prueba el código corregido**

Cada error es INTENCIONAL y comete un error típico de ingeniería.

---

## Programa 1: Área de Círculo ❌

```python
# Calcular área de un tanque circular de 2 m de diámetro
import math

radio = 1  # 2 m diámetro = 1 m radio
area = radio * radio  # ← ERROR AQUÍ

print(f"Área del tanque: {area} m²")
```

**Lo que imprime (incorrecto):**
```
Área del tanque: 1 m²
```

**Lo que DEBE imprimir:**
```
Área del tanque: 3.14 m²
```

**Pregunta:** ¿Dónde está el error? ¿Cuál es la fórmula correcta?

---

## Programa 2: Conversión de Unidades ❌

```python
# Convertir 5.5 metros a centímetros
metros = 5.5
centimetros = metros * 10  # ← ERROR AQUÍ

print(f"{metros} m = {centimetros} cm")
```

**Lo que imprime (incorrecto):**
```
5.5 m = 55 cm
```

**Lo que DEBE imprimir:**
```
5.5 m = 550 cm
```

**Pregunta:** ¿Cuál es el factor correcto de conversión?

---

## Programa 3: Verificación de Especificación ❌

```python
# Verificar si resistencia cumple especificación
especificacion = 210  # kg/cm²
resistencia_prueba = 245  # kg/cm²

if resistencia_prueba < especificacion:  # ← ERROR AQUÍ
    print("✓ CUMPLE especificación")
else:
    print("✗ NO CUMPLE")
```

**Lo que imprime (incorrecto):**
```
✗ NO CUMPLE
```

**Lo que DEBE imprimir:**
```
✓ CUMPLE especificación
```

**Pregunta:** ¿Cuál es el operador correcto?

---

## Programa 4: Variable Faltante ❌

```python
# Calcular peso total de vigas
numero_vigas = 5
# peso_viga = 120  ← ESTA LÍNEA ESTÁ COMENTADA (ERROR)

peso_total = numero_vigas * peso_viga  # ← ERROR: peso_viga no existe

print(f"Peso total: {peso_total} kg")
```

**Error al ejecutar:**
```
NameError: name 'peso_viga' is not defined
```

**Pregunta:** ¿Cuál es la corrección necesaria?

---

## Programa 5: Condición de Ciclo Incorrecta ❌

```python
# Imprimir tabla de precios de materiales (de Q1 a Q5)
precio = 1

while precio >= 5:  # ← ERROR AQUÍ
    print(f"Material: Q {precio}")
    precio += 1

print("--- Fin ---")
```

**Lo que imprime (incorrecto):**
```
Material: Q 5
Material: Q 6
Material: Q 7
... (infinito)
--- Fin ---
```

**Lo que DEBE imprimir:**
```
Material: Q 1
Material: Q 2
Material: Q 3
Material: Q 4
Material: Q 5
--- Fin ---
```

**Pregunta:** ¿Cuál es la condición correcta?

---

## Soluciones (Para Verificar)

### Solución 1: Área Círculo
**Error:** `radio * radio` es incorrecto. La fórmula de área de círculo es **A = π × r²**

**Código correcto:**
```python
import math
radio = 1
area = math.pi * (radio ** 2)  # o: math.pi * radio**2
print(f"Área del tanque: {area:.2f} m²")
```

### Solución 2: Conversión
**Error:** El factor es 10, pero debe ser **100** (1 metro = 100 centímetros)

**Código correcto:**
```python
metros = 5.5
centimetros = metros * 100
print(f"{metros} m = {centimetros} cm")
```

### Solución 3: Comparación
**Error:** Se usa `<` (menor que), pero debe ser `>=` (mayor o igual que)

**Código correcto:**
```python
if resistencia_prueba >= especificacion:
    print("✓ CUMPLE especificación")
else:
    print("✗ NO CUMPLE")
```

### Solución 4: Variable Faltante
**Error:** La variable está comentada. Se debe descomentar.

**Código correcto:**
```python
numero_vigas = 5
peso_viga = 120  # ← Se descomenta esta línea

peso_total = numero_vigas * peso_viga
print(f"Peso total: {peso_total} kg")
```

### Solución 5: Ciclo While
**Error:** Condición `precio >= 5` hace que comience EN 5 en lugar de 1. Debe ser `precio <= 5`

**Código correcto:**
```python
precio = 1

while precio <= 5:
    print(f"Material: Q {precio}")
    precio += 1

print("--- Fin ---")
```

---

## Resumen de Errores Típicos

| Error Tipo | Ejemplo | Solución |
|---|---|---|
| **Fórmula incorrecta** | `A = r*r` en lugar de `A = π*r²` | Verificar la fórmula matemática |
| **Unidad incorrecta** | Multiplicar por 10 en lugar de 100 | Convertir correctamente |
| **Operador incorrecto** | `<` en lugar de `>=` | Pensar en la lógica |
| **Variable no definida** | Línea comentada | Descomentar o definir |
| **Condición al revés** | `>=` en lugar de `<=` | Leer la condición cuidadosamente |

---

## Próxima Semana

Semana 10: **Funciones** - Cómo convertir estos cálculos en "fórmulas reutilizables"
