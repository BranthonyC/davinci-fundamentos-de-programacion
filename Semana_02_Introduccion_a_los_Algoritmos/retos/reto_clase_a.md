# Reto de Clase A: El Algoritmo de la Mezcla de Concreto

## Objetivo

Escribir un **pseudocódigo** y luego **código Python** para calcular los materiales necesarios para producir una cantidad de concreto de cierta resistencia.

---

## Contexto

En Guatemala, la norma mínima de concreto es **f'c = 210 kg/cm²**. Pero los ingenieros usan la siguiente tabla de **relación agua-cemento (w/c)** según la resistencia:

| f'c (kg/cm²) | w/c | Agua (L/m³) | Cemento (kg) |
|---|---|---|---|
| 175 | 0.60 | 180 | 300 |
| 210 | 0.57 | 180 | 315 |
| 280 | 0.50 | 190 | 380 |
| 350 | 0.45 | 200 | 444 |

---

## Paso 1: Escribir Pseudocódigo

Antes de codificar, describe los pasos en lenguaje natural:

```
ALGORITMO: Calcular Mezcla de Concreto

INICIO
  IMPRIMIR "Ingresa la resistencia deseada (f'c)"
  LEER f_c
  
  IMPRIMIR "Ingresa el volumen en m³"
  LEER volumen_m3
  
  // Determinar w/c según f'c
  SI f_c <= 175 ENTONCES
    w_c = 0.60
    agua_por_m3 = 180
    cemento_por_m3 = 300
  SINO SI f_c <= 210 ENTONCES
    w_c = 0.57
    agua_por_m3 = 180
    cemento_por_m3 = 315
  SINO SI f_c <= 280 ENTONCES
    w_c = 0.50
    agua_por_m3 = 190
    cemento_por_m3 = 380
  SINO
    w_c = 0.45
    agua_por_m3 = 200
    cemento_por_m3 = 444
  FIN SI
  
  // Calcular cantidades totales
  agua_total = agua_por_m3 * volumen_m3
  cemento_total = cemento_por_m3 * volumen_m3
  arena_total = cemento_total * 2.5  // Aproximado
  grava_total = cemento_total * 4.0  // Aproximado
  
  // Mostrar resultados
  IMPRIMIR "Para f'c = " + f_c + " kg/cm²"
  IMPRIMIR "Volumen = " + volumen_m3 + " m³"
  IMPRIMIR "Necesitas:"
  IMPRIMIR "  • Agua: " + agua_total + " kg"
  IMPRIMIR "  • Cemento: " + cemento_total + " kg"
  IMPRIMIR "  • Arena: " + arena_total + " kg"
  IMPRIMIR "  • Grava: " + grava_total + " kg"
FIN
```

---

## Paso 2: Código Python

```python
# ================================================
# ALGORITMO: CALCULADOR DE MEZCLA DE CONCRETO
# ================================================

print("=" * 60)
print("CALCULADOR DE MEZCLA DE CONCRETO")
print("=" * 60)

# Entrada de datos
f_c = float(input("\nIngresa f'c deseado (kg/cm²): "))
volumen_m3 = float(input("Ingresa volumen (m³): "))

# Determinar w/c y cantidades por m³
if f_c <= 175:
    w_c = 0.60
    agua_por_m3 = 180
    cemento_por_m3 = 300
elif f_c <= 210:
    w_c = 0.57
    agua_por_m3 = 180
    cemento_por_m3 = 315
elif f_c <= 280:
    w_c = 0.50
    agua_por_m3 = 190
    cemento_por_m3 = 380
else:
    w_c = 0.45
    agua_por_m3 = 200
    cemento_por_m3 = 444

# Calcular cantidades totales
agua_total = agua_por_m3 * volumen_m3
cemento_total = cemento_por_m3 * volumen_m3
arena_total = cemento_total * 2.5  # Aproximado
grava_total = cemento_total * 4.0  # Aproximado

# Mostrar resultados
print("\n" + "-" * 60)
print("RESULTADOS")
print("-" * 60)
print(f"Resistencia (f'c): {f_c} kg/cm²")
print(f"Relación agua-cemento (w/c): {w_c}")
print(f"Volumen total: {volumen_m3} m³")

print("\nMATERIALES NECESARIOS:")
print(f"  • Agua:    {agua_total:,.0f} kg ({agua_total:,.0f} litros)")
print(f"  • Cemento: {cemento_total:,.0f} kg")
print(f"  • Arena:   {arena_total:,.0f} kg")
print(f"  • Grava:   {grava_total:,.0f} kg")

# Cálculo de peso total y costo (bonus)
peso_total = agua_total + cemento_total + arena_total + grava_total
costo_por_m3 = 2500  # Quetzales (aproximado)
costo_total = costo_por_m3 * volumen_m3

print(f"\nPeso total: {peso_total:,.0f} kg")
print(f"Costo estimado (Q {costo_por_m3}/m³): Q {costo_total:,.2f}")

print("=" * 60)
```

---

## Salida Esperada

```
============================================================
CALCULADOR DE MEZCLA DE CONCRETO
============================================================

Ingresa f'c deseado (kg/cm²): 210
Ingresa volumen (m³): 1.5

------------------------------------------------------------
RESULTADOS
------------------------------------------------------------
Resistencia (f'c): 210 kg/cm²
Relación agua-cemento (w/c): 0.57
Volumen total: 1.5 m³

MATERIALES NECESARIOS:
  • Agua:    270 kg (270 litros)
  • Cemento: 472 kg
  • Arena:   1,182 kg
  • Grava:   1,890 kg

Peso total: 3,814 kg
Costo estimado (Q 2,500/m³): Q 3,750.00
============================================================
```

---

## Variantes (Desafíos Adicionales)

### Variante 1: Agregar verificación de slump

```python
print("¿Cuál es el slump deseado (cm)? (0-20)")
slump = float(input())

if slump < 5:
    print("⚠️ Mezcla muy seca, puede no fluir bien")
elif slump > 15:
    print("⚠️ Mezcla muy húmeda, resistencia comprometida")
else:
    print("✓ Slump dentro del rango")
```

### Variante 2: Calcular número de sacos

```python
peso_saco_cemento = 42.5  # kg por saco (norma)
sacos_necesarios = cemento_total / peso_saco_cemento
print(f"Sacos de cemento: {sacos_necesarios:.1f}")
```

### Variante 3: Guardar en archivo (próximas semanas)

---

## Criterios de Éxito

✓ Pseudocódigo está bien estructurado  
✓ Código Python corre sin errores  
✓ Acepta entrada del usuario  
✓ Calcula correctamente según f'c  
✓ Muestra resultados formateados  
✓ (Bonus) Calcula costo aproximado  

