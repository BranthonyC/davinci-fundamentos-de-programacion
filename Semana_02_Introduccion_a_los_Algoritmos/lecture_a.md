# ¿Qué es un Algoritmo? Procedimientos en Ingeniería Civil

## Introducción: Algoritmos en la Vida Real

Un **algoritmo** es simplemente un **conjunto de pasos exactos en orden** para lograr algo.

**Analogía de construcción:**

> **Procedimiento de Obra: "Cómo hacer concreto"**
>
> 1. Medir agua: 180 litros
> 2. Verter en mezcla
> 3. Agregar cemento: 420 kg
> 4. Mezclar 2 minutos
> 5. Agregar arena: 630 kg
> 6. Mezclar 3 minutos
> 7. Agregar grava: 1050 kg
> 8. Mezclar 5 minutos
> 9. Revisar consistencia (slump test)
> 10. Transportar inmediatamente
>
> **Si te saltás un paso, el concreto no sirve.**

Ese es un **algoritmo de construcción**.

---

## ¿Qué es un Algoritmo en Programación?

Un algoritmo es exactamente lo mismo, pero **en código**:

```python
# Algoritmo: Cómo calcular el volumen de una columna cilíndrica

# Paso 1: Obtener datos
diametro = 0.30  # metros
altura = 3.0     # metros

# Paso 2: Calcular radio
radio = diametro / 2

# Paso 3: Aplicar fórmula
import math
volumen = math.pi * (radio ** 2) * altura

# Paso 4: Mostrar resultado
print(f"Volumen: {volumen:.4f} m³")
```

**Cada línea es un "paso" del algoritmo.**

---

## Características de un Buen Algoritmo

### 1. **Preciso**
Cada paso debe ser claro, sin ambigüedad.

**Malo:** "Agrega cemento" (¿cuánto?)  
**Bueno:** "Agrega 420 kg de cemento Portland"

### 2. **Completo**
Todos los pasos necesarios están ahí.

**Malo:** Calcular volumen sin especificar fórmula  
**Bueno:** V = π × r² × h (fórmula explícita)

### 3. **Ordenado**
El orden importa. No puedes agregar grava antes de mezclar agua y cemento.

### 4. **Finito**
El algoritmo debe terminar en algún momento (no ciclo infinito).

---

## Ejemplo Ingenieril: Verificación de Concreto

**Problema:** Tienes muestras de concreto y necesitas saber si cumplen la norma.

**Norma guatemalteca:** f'c mínimo = 210 kg/cm²

### Algoritmo en Lenguaje Natural

```
ALGORITMO: Verificar si concreto cumple norma

Paso 1: Obtener el f'c medido de la muestra
Paso 2: Definir f'c mínimo = 210 kg/cm²
Paso 3: Comparar: ¿f'c medido >= 210?
Paso 4a: Si SÍ → Imprimir "APROBADO"
Paso 4b: Si NO → Imprimir "RECHAZADO"
Paso 5: Fin
```

### Algoritmo en Código Python

```python
# Obtener datos
f_prime_medido = 215  # kg/cm²
f_prime_minimo = 210  # kg/cm²

# Comparar
if f_prime_medido >= f_prime_minimo:
    print("APROBADO - El concreto cumple norma")
else:
    print("RECHAZADO - El concreto NO cumple norma")
```

---

## Algoritmo Más Complejo: Diseño de Mezcla de Concreto

Este es un algoritmo **real** que usan los ingenieros:

### Datos Iniciales
- Resistencia deseada (f'c)
- Asentamiento (slump)
- Tamaño máximo de agregado
- Relación agua-cemento (w/c)

### Pasos del Algoritmo

```
1. DETERMINAR LA RELACIÓN AGUA-CEMENTO (w/c)
   Basado en f'c deseado y normas
   
   Ejemplo: si f'c = 210 kg/cm² → w/c ≈ 0.57

2. CALCULAR VOLUMEN DE AGUA
   Según asentamiento deseado
   
   Ejemplo: Para slump = 7.5 cm → 180 litros/m³

3. CALCULAR CANTIDAD DE CEMENTO
   Cemento = Agua / (w/c)
   
   Ejemplo: 180 / 0.57 = 315 kg

4. CALCULAR VOLUMEN DE AGREGADOS
   Arena + Grava = 1 m³ - Agua - Cemento (volúmenes)
   
5. DISTRIBUIR ENTRE ARENA Y GRAVA
   Típicamente: 40% arena, 60% grava
   
6. VERIFICAR QUE LA MEZCLA SEA CONSISTENTE
   
7. AJUSTAR SI ES NECESARIO
   
8. FIN
```

---

## Ejemplo Simplificado en Código

```python
# ALGORITMO: Diseño de Mezcla de Concreto (simplificado)

print("=" * 60)
print("CALCULADOR DE MEZCLA DE CONCRETO")
print("=" * 60)

# Paso 1: Datos iniciales
volumen_m3 = 1.0  # 1 metro cúbico de concreto
f_prime = 210     # kg/cm² deseado

# Paso 2: Determinar relación agua-cemento
if f_prime <= 175:
    w_c = 0.60
elif f_prime <= 210:
    w_c = 0.57
else:
    w_c = 0.50

print(f"\nPara f'c = {f_prime} kg/cm²")
print(f"Relación agua-cemento (w/c) = {w_c}")

# Paso 3: Calcular agua
agua_litros = 180  # litros por m³
agua_kg = agua_litros  # 1 litro ≈ 1 kg

# Paso 4: Calcular cemento
cemento_kg = agua_kg / w_c

# Paso 5: Calcular agregados (arena + grava)
arena_kg = cemento_kg * 2.5  # aproximadamente
grava_kg = agua_kg + cemento_kg + arena_kg * 0.5  # ajuste

print(f"\nPara {volumen_m3} m³ de concreto necesitas:")
print(f"  • Agua: {agua_kg:.0f} kg")
print(f"  • Cemento: {cemento_kg:.0f} kg")
print(f"  • Arena: {arena_kg:.0f} kg")
print(f"  • Grava: {grava_kg:.0f} kg")

total_kg = agua_kg + cemento_kg + arena_kg + grava_kg
print(f"\nPeso total: {total_kg:.0f} kg")

print("=" * 60)
```

---

## Algoritmos que Usan los Ingenieros Civiles

| Algoritmo | Entrada | Salida | Ejemplo |
|---|---|---|---|
| Cálculo de área | Dimensiones | m² | Área de lote: 10×15=150m² |
| Diseño de mezcla | f'c, slump | kg de cada material | Cemento, arena, grava |
| Verificación de carga | Carga, capacidad | PASA/FALLA | ¿Aguanta la columna? |
| Presupuesto | Precios, cantidades | Q total | Costo de obra |
| Clasificación de suelo | Propiedades | Tipo de suelo | Arcilla, arena, limo |

---

## ¿Por Qué es Importante Aprender Algoritmos?

1. **Claridad**: Te obliga a pensar en **orden** de los pasos
2. **Reutilización**: Un buen algoritmo se puede usar 1000 veces sin cambios
3. **Comunicación**: Otros ingenieros pueden entender tu lógica
4. **Eficiencia**: Un algoritmo bien diseñado ahorra tiempo y dinero
5. **Confiabilidad**: Si el algoritmo es correcto, el código siempre funcionará

---

## De Aquí a Pseudocódigo

La **próxima clase** veremos:
- **Pseudocódigo**: escribir algoritmos antes de código (usando lenguaje casi natural)
- **Flowcharts (diagramas de flujo)**: dibujar el algoritmo visualmente
- Así los ingenieros entienden tu lógica sin necesidad de conocer Python

---

## Ejercicio Rápido: Tu Algoritmo

Escribe los pasos para:
**"Calcular el costo de una losa de concreto"**

Ejemplo:
```
Paso 1: Obtener dimensiones de la losa (largo, ancho, espesor)
Paso 2: Calcular área = largo × ancho
Paso 3: Calcular volumen = área × espesor
Paso 4: Calcular precio = volumen × costo_por_m³
Paso 5: Mostrar el precio total
```

---

## Resumen

- ✓ Un **algoritmo** = procedimiento de pasos exactos en orden
- ✓ Ingeniería ya usa algoritmos (procedimientos de obra)
- ✓ Programación es escribir algoritmos en código
- ✓ Un algoritmo debe ser: preciso, completo, ordenado, finito
- ✓ Próxima clase: dibujar algoritmos con flowcharts

