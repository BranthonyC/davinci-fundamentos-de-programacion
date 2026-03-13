# Programación Secuencial: INPUT → PROCESO → OUTPUT

## Objetivo

Dominar el flujo: **obtener datos → procesarlos → mostrar resultados**.

---

## Estructura Básica

```python
# 1. INPUT (Entrada)
dato1 = input("Pregunta: ")
dato2 = float(input("Número: "))

# 2. PROCESS (Procesamiento)
resultado = dato1 * dato2

# 3. OUTPUT (Salida)
print(f"Resultado: {resultado}")
```

---

## Ejemplo: Calculador de Costo de Material

```python
# INPUT
cantidad = float(input("Cantidad (unidades): "))
precio_unitario = float(input("Precio unitario (Q): "))

# PROCESS
subtotal = cantidad * precio_unitario
iva = subtotal * 0.12
total = subtotal + iva

# OUTPUT
print(f"\nSubtotal: Q {subtotal:,.2f}")
print(f"IVA (12%): Q {iva:,.2f}")
print(f"TOTAL: Q {total:,.2f}")
```

---

## Programa Más Complejo: Presupuesto de Construcción

```python
print("=== PRESUPUESTO DE CONSTRUCCIÓN ===\n")

# INPUT
proyecto = input("Nombre del proyecto: ")
area = float(input("Área (m²): "))
costo_base_m2 = float(input("Costo base (Q/m²): "))

# PROCESS
costo_materiales = area * costo_base_m2
costo_mano_obra = costo_materiales * 0.30  # 30%
costo_admin = costo_materiales * 0.10  # 10%
ganancia = costo_materiales * 0.15  # 15%

costo_total = costo_materiales + costo_mano_obra + costo_admin + ganancia

# OUTPUT
print(f"\n--- DESGLOSE ---")
print(f"Materiales: Q {costo_materiales:,.2f}")
print(f"Mano de obra: Q {costo_mano_obra:,.2f}")
print(f"Administración: Q {costo_admin:,.2f}")
print(f"Ganancia: Q {ganancia:,.2f}")
print(f"\nTOTAL: Q {costo_total:,.2f}")
print(f"Por m²: Q {costo_total/area:,.2f}/m²")
```

---

## Múltiples Cálculos Secuenciales

```python
# Ejemplo: Diseño de mezcla

# INPUT
volumen = float(input("Volumen de concreto (m³): "))
f_c = float(input("f'c deseado (kg/cm²): "))

# PROCESS 1: Determinar materiales por m³
if f_c <= 210:
    agua = 180
    cemento = 315
    w_c = 0.57
else:
    agua = 190
    cemento = 380
    w_c = 0.50

# PROCESS 2: Calcular totales
agua_total = agua * volumen
cemento_total = cemento * volumen
sacos = cemento_total / 42.5

# PROCESS 3: Calcular costo
costo = (agua_total * 2) + (cemento_total * 5)

# OUTPUT
print(f"\nPara {volumen} m³:")
print(f"Agua: {agua_total:.0f} L")
print(f"Cemento: {cemento_total:.0f} kg ({sacos:.0f} sacos)")
print(f"Costo: Q {costo:,.2f}")
```

---

## Buenas Prácticas

1. **Comentarios:** Explica cada sección
2. **Variables descriptivas:** `area_total` no `a`
3. **Formato:** Deja espacios claros entre INPUT, PROCESS, OUTPUT
4. **Validación:** (próximas clases)

---

## Resumen

- ✓ **Secuencial:** línea por línea, en orden
- ✓ **Estructura:** INPUT → PROCESS → OUTPUT
- ✓ **Múltiples pasos:** Cada cálculo es un paso
- ✓ **Próxima semana:** Repetir pasos con ciclos (while/for)

