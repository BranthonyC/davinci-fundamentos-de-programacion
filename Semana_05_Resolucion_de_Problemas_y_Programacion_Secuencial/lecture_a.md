# Resolución de Problemas: Metodología Ingenieril

## Objetivo

Aprender el **proceso de diseño** que usan los ingenieros y traducirlo a código.

---

## Método de Pólya (Adaptado a Ingeniería)

### Paso 1: Entender el Problema

¿Qué necesito calcular?
- Volumen de excavación
- Costo total del proyecto
- Resistencia estructural

**Ejemplo:** "Calcular volumen de tierra a excavar para fundación rectangular"

### Paso 2: Identificar Datos de Entrada

¿Qué datos tengo?
- Dimensiones (ancho, largo, profundidad)
- Datos de la obra (extra space, densidad del suelo)

**Ejemplo:**
```
Ancho: 2.5 m
Largo: 3.0 m
Profundidad: 1.8 m
Espacio de trabajo: 0.5 m cada lado
```

### Paso 3: Diseñar Estrategia (Algoritmo)

¿Cómo calculo? ¿Qué fórmula uso?

**Volumen = (ancho + espacio) × (largo + espacio) × profundidad**

### Paso 4: Ejecutar (Código)

Traduce el algoritmo a Python

### Paso 5: Verificar Resultado

¿Tiene sentido? ¿Las unidades son correctas?

---

## Ejemplo Completo: Excavación de Fundación

### Paso 1: Entender
"Calcular volumen de excavación de 5 fundaciones"

### Paso 2: Datos
- Dimensiones de c/u (ancho, largo, profundidad)
- Espacio de trabajo: 0.5 m cada lado

### Paso 3: Estrategia
```
Para CADA fundación:
  1. Ancho_total = ancho + 1.0 (0.5 a cada lado)
  2. Largo_total = largo + 1.0
  3. Volumen = ancho_total × largo_total × profundidad
  4. Sumar a total
Mostrar volumen total
```

### Paso 4: Código
```python
fundaciones = [
    (2.5, 3.0, 1.8),  # ancho, largo, profundidad
    (2.5, 3.0, 1.8),
    (2.0, 2.5, 2.0),
    (3.0, 3.5, 1.8),
    (2.5, 3.0, 1.8),
]

espacio_trabajo = 0.5
volumen_total = 0

for ancho, largo, profundidad in fundaciones:
    ancho_total = ancho + (2 * espacio_trabajo)
    largo_total = largo + (2 * espacio_trabajo)
    volumen = ancho_total * largo_total * profundidad
    volumen_total += volumen

print(f"Volumen total: {volumen_total:.2f} m³")
```

### Paso 5: Verificar
¿Tiene sentido 18 m³? Sí, aproximadamente.

---

## Estructura de un Programa Secuencial

```python
# 1. ENTRADA: Obtener datos
ancho = float(input("Ancho: "))
largo = float(input("Largo: "))

# 2. PROCESAMIENTO: Hacer cálculos
area = ancho * largo
volumen = area * 0.15  # asumiendo 15 cm de espesor

# 3. SALIDA: Mostrar resultados
print(f"Volumen: {volumen:.2f} m³")
```

---

## Programa Secuencial Completo: Presupuesto de Losa

```python
print("=== PRESUPUESTO DE LOSA ===\n")

# ENTRADA
largo = float(input("Largo (m): "))
ancho = float(input("Ancho (m): "))
espesor = float(input("Espesor (m): "))

# PROCESAMIENTO
area = largo * ancho
volumen = area * espesor
concreto_kg = volumen * 2400  # Densidad
acero_kg = area * 15  # 15 kg/m²

costo_concreto = concreto_kg * 5  # Q 5 por kg
costo_acero = acero_kg * 20  # Q 20 por kg
costo_mano_obra = area * 200  # Q 200 por m²

costo_total = costo_concreto + costo_acero + costo_mano_obra

# SALIDA
print(f"\n--- ESPECIFICACIONES ---")
print(f"Área: {area:.2f} m²")
print(f"Volumen: {volumen:.2f} m³")

print(f"\n--- MATERIALES ---")
print(f"Concreto: {concreto_kg:,.0f} kg")
print(f"Acero: {acero_kg:,.0f} kg")

print(f"\n--- COSTOS ---")
print(f"Concreto: Q {costo_concreto:,.2f}")
print(f"Acero: Q {costo_acero:,.2f}")
print(f"Mano de obra: Q {costo_mano_obra:,.2f}")
print(f"TOTAL: Q {costo_total:,.2f}")
```

---

## Resumen

- ✓ **Paso 1:** Entender el problema
- ✓ **Paso 2:** Identificar datos
- ✓ **Paso 3:** Diseñar algoritmo
- ✓ **Paso 4:** Codificar
- ✓ **Paso 5:** Verificar

Esto es EXACTAMENTE lo que hace un ingeniero en la realidad.

