# Semana 09 - Clase A: Repaso Interactivo - Ingeniería Civil en Código

## Hook Motivador
**"Vamos a repasar todos los conceptos usando problemas reales de ingeniería civil que vas a ver en tu carrera."**

Hasta ahora has aprendido:
- **Variables**: guardar datos de tu proyecto
- **Condicionales**: verificar si una estructura cumple especificaciones
- **Ciclos (while/for)**: calcular cantidades de materiales, generar tablas

Hoy: cada concepto = un problema REAL de ingeniería civil.

---

## 1. VARIABLES: Medidas del Proyecto

### Problema sin Python (20 minutos)
Una columna de concreto tiene dimensiones:
- Base: 30 cm × 30 cm
- Altura: 3.2 m

Calcular:
1. Área de la base (en cm²)
2. Volumen total (en cm³)
3. Peso total (si ρ_concreto = 2400 kg/m³)

**Pasos a mano:**
```
Área = 30 × 30 = 900 cm²
Volumen = 900 cm² × 320 cm = 288,000 cm³ = 0.288 m³
Peso = 0.288 m³ × 2400 kg/m³ = 691.2 kg
```

### Con Python (10 segundos)
```python
# Variables con unidades claras
base_cm = 30
altura_cm = 320  # 3.2 m = 320 cm
densidad_kg_m3 = 2400

# Cálculos
area_cm2 = base_cm ** 2
volumen_m3 = (area_cm2 / 10000) * (altura_cm / 100)
peso_kg = volumen_m3 * densidad_kg_m3

print(f"Área base: {area_cm2} cm²")
print(f"Volumen: {volumen_m3} m³")
print(f"Peso: {peso_kg} kg")
```

**Ahora tienes las variables.** Reutilízalas para otros cálculos, cambia un valor y todo se recalcula automáticamente.

---

## 2. CONDICIONALES: Verificación de Especificaciones

### Problema sin Python (15 minutos)
Una especificación estructural dice:
- Resistencia mínima requerida: f'c = 210 kg/cm²
- Tu muestra de concreto: f'c = 245 kg/cm²
- Hay que verificar manualmente si cumple

### Con Python (2 segundos)
```python
fc_requerido = 210  # kg/cm² - especificación
fc_prueba = 245     # kg/cm² - resultado de laboratorio

if fc_prueba >= fc_requerido:
    print("✓ CUMPLE especificación")
    diferencia = fc_prueba - fc_requerido
    print(f"  Excede en {diferencia} kg/cm²")
else:
    print("✗ NO CUMPLE - Rechazado")
```

### Múltiples condiciones: Clasificación de suelos
```python
# Datos del suelo
plasticidad = 35  # Índice de plasticidad (%)
humedad = 18      # % de humedad

# Clasificación
if plasticidad < 7:
    tipo = "Arena"
elif plasticidad < 20:
    tipo = "Limo"
else:
    tipo = "Arcilla"

if humedad > 20:
    estado = "Saturado"
elif humedad > 10:
    estado = "Húmedo"
else:
    estado = "Seco"

print(f"Tipo: {tipo}, Estado: {estado}")
```

---

## 3. CICLO WHILE: Sumatorias Acumuladas

### Problema sin Python (25 minutos)
Tienes 5 materiales para una obra:
- Material A: Q 1200
- Material B: Q 850
- Material C: Q 2100
- Material D: Q 450
- Material E: Q 1900

Calcular presupuesto total (acumulando manualmente).

### Con Python (5 segundos - sin código, solo datos)
```python
# Agregar materiales uno a uno
presupuesto = 0
materiales = [1200, 850, 2100, 450, 1900]

indice = 0
while indice < len(materiales):
    presupuesto += materiales[indice]
    print(f"Material {indice+1}: Q {materiales[indice]} | Total: Q {presupuesto}")
    indice += 1

print(f"\n=== PRESUPUESTO TOTAL: Q {presupuesto} ===")
```

### Verificar presupuesto máximo
```python
presupuesto = 0
indice = 0
presupuesto_maximo = 10000  # Q máximo disponible

while indice < len(materiales) and presupuesto < presupuesto_maximo:
    presupuesto += materiales[indice]
    indice += 1

if presupuesto > presupuesto_maximo:
    print(f"⚠️  Excede presupuesto: Q {presupuesto - presupuesto_maximo}")
else:
    print(f"✓ Dentro de presupuesto. Sobrante: Q {presupuesto_maximo - presupuesto}")
```

---

## 4. CICLO FOR: Generar Tablas de Datos

### Problema sin Python (30 minutos)
Especificación estructural: para una columna, la profundidad mínima de cimentación depende de la carga:

| Carga (Toneladas) | Profundidad (m) |
|---|---|
| 5 | 0.8 |
| 6 | 1.0 |
| ... | ... |
| 15 | 3.0 |

Hacer tabla manualmente = extremadamente tedioso.

### Con Python (3 segundos)
```python
# Fórmula ingeniería: Profundidad = 0.2 × Carga + 0.0
print("TABLA: Relación Carga vs Profundidad de Cimentación")
print("-" * 50)
print(f"{'Carga (T)':^15} | {'Profundidad (m)':^20}")
print("-" * 50)

for carga in range(5, 16):  # Carga de 5 a 15 T
    profundidad = 0.2 * carga  # Fórmula ficticia pero realista
    print(f"{carga:^15} | {profundidad:^20.2f}")

print("-" * 50)
```

### Suma acumulada con for: Cantidad total de bloques
```python
# Construir un muro de 10 m de largo × 3 m de alto
# Cada bloque: 0.20 m × 0.20 m

largo = 10
alto = 3
lado_bloque = 0.20

bloques_largo = int(largo / lado_bloque)
bloques_alto = int(alto / lado_bloque)

print(f"Bloques por fila (largo): {bloques_largo}")
print(f"Filas (alto): {bloques_alto}")

total_bloques = 0
for fila in range(1, bloques_alto + 1):
    bloques_en_fila = bloques_largo
    total_bloques += bloques_en_fila
    print(f"Fila {fila}: {bloques_en_fila} bloques | Total acumulado: {total_bloques}")

print(f"\nTOTAL BLOQUES NECESARIOS: {total_bloques}")
```

---

## Resumen de Conceptos

| Concepto | Uso en Ingeniería Civil | Ejemplo |
|---|---|---|
| **Variables** | Guardar medidas, costos, especificaciones | `base_cm = 30`, `fc_requerido = 210` |
| **Condicionales** | Verificar si cumple especificaciones, clasificar | `if fc_prueba >= fc_requerido:` |
| **While** | Acumular sumas, procesar lista de datos | Sumar presupuesto de materiales |
| **For** | Generar tablas, repetir cálculo | Tabla de cargas vs profundidad |

---

## Ejercicio Rápido en Clase

**Ahora tú: código pequeño en 2 minutos**

Una viga de concreto tiene:
- Largo: 5 m
- Ancho: 0.25 m
- Alto: 0.40 m
- Densidad concreto: 2400 kg/m³

Escribe variables para estas medidas y calcula el peso total.

```python
# Tu código aquí
```

**Respuesta esperada:** ~120 kg
