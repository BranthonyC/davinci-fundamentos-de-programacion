# Retos Clase A - Semana 09: 5 Mini-Retos de Ingeniería Civil

Resuelve cada reto en MÁXIMO 5 minutos. Usa Python.

---

## Reto 1: Volumen de Concreto para Columnas

Una estructura tiene **8 columnas idénticas**:
- Base: 30 cm × 30 cm
- Altura: 3.2 m
- Densidad concreto: 2400 kg/m³

**Calcula:**
1. Volumen total de concreto (en m³)
2. Peso total (en kg)
3. Costo total si el concreto cuesta Q1500/m³

**Entrada esperada:** (código con variables)
**Salida esperada:**
```
Volumen total: 2.304 m³
Peso total: 5,529.6 kg
Costo total: Q 3,456.00
```

---

## Reto 2: Verificación de Especificación

Se hizo una prueba de resistencia de concreto:
- Especificación mínima requerida: **f'c = 210 kg/cm²**
- Resultado de prueba: **f'c = 245 kg/cm²**

**Escribe código que:**
1. Verifique si cumple la especificación
2. Si cumple: imprima "✓ CUMPLE" + por cuánto excede
3. Si no cumple: imprima "✗ RECHAZADO" + cuánto le falta

**Prueba con:**
- Caso 1: 245 kg/cm² (debe cumplir)
- Caso 2: 185 kg/cm² (no debe cumplir)

---

## Reto 3: Presupuesto Total (Ciclo While)

Tienes una lista de 5 materiales para una obra:

```
Material 1: Q 1,200
Material 2: Q 850
Material 3: Q 2,100
Material 4: Q 450
Material 5: Q 1,900
```

**Escribe un programa con WHILE que:**
1. Acumule el costo total
2. Imprima cada material + costo acumulado
3. Al final, imprima el total

**Salida esperada:**
```
Material 1: Q 1,200 | Total: Q 1,200
Material 2: Q 850   | Total: Q 2,050
Material 3: Q 2,100 | Total: Q 4,150
Material 4: Q 450   | Total: Q 4,600
Material 5: Q 1,900 | Total: Q 6,500

PRESUPUESTO TOTAL: Q 6,500
```

---

## Reto 4: Tabla de Cargas vs Profundidad (Ciclo For)

Una especificación ingeniería dice:
- Para cada tonelada de carga, la profundidad mínima de cimentación = 0.2 m + 0.0 m

**Genera una tabla con FOR que muestre:**
- Carga de 5T a 15T en pasos de 1T
- Profundidad requerida para cada carga

**Salida esperada:**
```
TABLA: Carga vs Profundidad Cimentación
─────────────────────────────────────
Carga (T)  | Profundidad (m)
─────────────────────────────────────
5          | 1.00
6          | 1.20
7          | 1.40
...
15         | 3.00
─────────────────────────────────────
```

---

## Reto 5: Clasificación de Suelo

Tienes un análisis de suelo:
- Índice de Plasticidad (IP): 35%
- Humedad: 18%

**Clasificación por plasticidad:**
- IP < 7%: Arena
- 7% ≤ IP < 20%: Limo
- IP ≥ 20%: Arcilla

**Clasificación por humedad:**
- Humedad > 20%: Saturado
- 10% ≤ Humedad ≤ 20%: Húmedo
- Humedad < 10%: Seco

**Escribe código que:**
1. Determine el tipo de suelo
2. Determine el estado de humedad
3. Imprima una **recomendación**:
   - Si es Arcilla Saturada: "❌ No es apto para cimentación"
   - Si es Arena Seca: "✓ Excelente para cimentación"
   - Otros: "⚠️ Requiere análisis adicional"

**Salida esperada:**
```
Tipo de suelo: Arcilla
Estado: Húmedo
Recomendación: ⚠️ Requiere análisis adicional
```

---

## Soluciones Esperadas (Después de Clase)

Se proporcionarán las soluciones para auto-evaluación.

---

## Consejos para Resolver

1. **Reto 1**: Variables + Aritmética
2. **Reto 2**: Variables + IF/ELSE
3. **Reto 3**: WHILE + acumulador
4. **Reto 4**: FOR + rango
5. **Reto 5**: Múltiples IF/ELIF

Usa formato F-strings para salida limpia: `f"Valor: {variable:,.2f}"`
