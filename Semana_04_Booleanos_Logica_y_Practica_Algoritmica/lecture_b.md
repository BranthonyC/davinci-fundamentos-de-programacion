# Estructuras Condicionales: if/elif/else

## Objetivo

Usar booleanos para **tomar decisiones** en el código: si X es verdadero, haz A; si no, haz B.

---

## if: Si es verdadero...

```python
if condicion:
    # hacer esto si es verdadero
```

**Ejemplo:**

```python
f_c = 215
if f_c >= 210:
    print("APROBADO")
```

---

## else: Si no es verdadero...

```python
if condicion:
    # hacer si es verdadero
else:
    # hacer si es falso
```

**Ejemplo:**

```python
f_c = 200
if f_c >= 210:
    print("APROBADO")
else:
    print("RECHAZADO")
```

---

## elif: Múltiples condiciones

```python
if condicion1:
    # hacer esto
elif condicion2:
    # hacer esto (si condicion1 falsa)
elif condicion3:
    # hacer esto (si 1 y 2 falsas)
else:
    # hacer esto (todas falsas)
```

**Ejemplo: Clasificar Suelo**

```python
indice_plasticidad = 20

if indice_plasticidad < 15:
    tipo_suelo = "Arena"
elif indice_plasticidad < 30:
    tipo_suelo = "Limo"
else:
    tipo_suelo = "Arcilla"

print(f"Tipo de suelo: {tipo_suelo}")
```

---

## Ejemplo Ingenieril Completo: Clasificador de Concreto

```python
f_c = float(input("f'c (kg/cm²): "))

if f_c < 175:
    clasificacion = "Bajo"
    uso = "No recomendado para estructura"
elif f_c < 210:
    clasificacion = "Estándar"
    uso = "Estructuras simples, vivienda"
elif f_c < 280:
    clasificacion = "Intermedio"
    uso = "Edificios medianos"
elif f_c < 350:
    clasificacion = "Alto"
    uso = "Estructuras especiales, puentes"
else:
    clasificacion = "Muy Alto"
    uso = "Aplicaciones especializadas"

print(f"Clasificación: {clasificacion}")
print(f"Uso recomendado: {uso}")
```

---

## Anidamiento: if dentro de if

```python
if es_seguro:
    if cumple_norma:
        print("PROYECTO APROBADO")
    else:
        print("REVISAR NORMAS")
else:
    print("RECHAZADO POR SEGURIDAD")
```

---

## Ejemplo: Verificador de Carga Completo

```python
print("=== VERIFICADOR DE CARGA ===\n")

carga = float(input("Carga actuante (kg): "))
capacidad = float(input("Capacidad (kg): "))
fs_minimo = 1.5

factor_seguridad = capacidad / carga

print(f"\nFactor de seguridad: {factor_seguridad:.2f}")

if factor_seguridad >= fs_minimo:
    if factor_seguridad >= 2.0:
        print("✓ MUY SEGURO")
    elif factor_seguridad >= 1.5:
        print("✓ SEGURO")
    else:
        print("⚠ MARGINAL")
else:
    deficit = carga - (capacidad / fs_minimo)
    print(f"✗ NO CUMPLE")
    print(f"Aumentar capacidad en: {deficit:,.0f} kg")
```

---

## Sintaxis Correcta: Indentación (sangría)

**IMPORTANTE:** Python usa la **indentación** (espacios) para definir bloques.

```python
# CORRECTO
if f_c >= 210:
    print("OK")
else:
    print("NO")

# INCORRECTO (error de indentación)
if f_c >= 210:
print("OK")  # ← SIN SANGRÍA
```

---

## Condiciones Complejas

```python
# AND
if capacidad >= carga and factor_seguridad >= 1.5:
    print("PASA")

# OR
if tipo_suelo == "Arena" or tipo_suelo == "Grava":
    print("Buen suelo de cimentación")

# NOT
if not es_lluvioso:
    print("Buenas condiciones para construir")

# Combinadas
if (carga_ok and factor_ok) and not tiene_grietas:
    print("APROBADO")
```

---

## Resumen

- ✓ **if:** ejecuta si verdadero
- ✓ **else:** ejecuta si falso
- ✓ **elif:** múltiples condiciones
- ✓ **Indentación:** Python usa espacios para bloques
- ✓ **Condiciones complejas:** and, or, not

---

## Próxima Clase

**Ciclos:** repetir código múltiples veces con while y for.

