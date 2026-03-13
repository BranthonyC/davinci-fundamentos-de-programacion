# Semana 09 - Clase B: Descomposición de Problemas de Ingeniería

## Hook Motivador
**"Antes del examen, vamos a aprender el VERDADERO poder de Python: resolver un problema complejo descomponiéndolo en partes pequeñas."**

Un ingeniero NUNCA intenta resolver un proyecto de una vez. Lo descompone:
1. Entiende qué necesitas (datos de entrada)
2. Identifica cálculos intermedios (paso a paso)
3. Ensambla todo (resultado final)

---

## Ejemplo Completo: Presupuesto de Casa Pequeña

### Paso 1: Entender el Problema (SIN código)

**Entrada (Input):**
- Área total de la casa: m²
- Material de cimientos: concreto
- Material de paredes: block de concreto
- Nivel de acabados: económico / medio / premium

**Proceso (¿Qué calcula un ingeniero?):**
1. Perímetro de la casa (para calcular longitud de cimientos)
2. Cantidad de concreto para cimientos
3. Cantidad de bloques para paredes
4. Costo total de materiales

**Salida (Output):**
- Desglose de costos por partida
- Costo total en quetzales
- Costo por m²

---

## Paso 2: Estructura en Código

```python
# ===== ENTRADA DE DATOS =====
area_m2 = 100  # metros cuadrados
perimetro_m = 40  # metros (estimado para 100 m²)

# ===== PRECIOS UNITARIOS (Guatemala, 2026) =====
precio_concreto_m3 = 1500  # Q por m³
precio_block_m2 = 80       # Q por m² de pared
precio_pintura_m2 = 25     # Q por m² de pared
precio_azulejo_m2 = 150    # Q por m² de baño

# ===== CÁLCULOS PASO A PASO =====

# 1. Cimientos (concreto)
prof_cimientos = 0.8  # metros (profundidad estándar)
ancho_cimientos = 0.4  # metros (ancho estándar)
volumen_cimientos = perimetro_m * prof_cimientos * ancho_cimientos
costo_cimientos = volumen_cimientos * precio_concreto_m3

# 2. Paredes
altura_paredes = 2.8  # metros
area_paredes = perimetro_m * altura_paredes
costo_blocks = area_paredes * precio_block_m2
costo_pintura = area_paredes * precio_pintura_m2

# 3. Azulejos baño (ejemplo: baño 2m × 1.5m)
area_bano = 2 * 1.5
costo_azulejos = area_bano * precio_azulejo_m2

# ===== RESULTADO =====
costo_total = costo_cimientos + costo_blocks + costo_pintura + costo_azulejos

print("=" * 60)
print("PRESUPUESTO CASA HABITACIÓN")
print("=" * 60)
print(f"Área total: {area_m2} m²")
print(f"Perímetro: {perimetro_m} m")
print("-" * 60)
print(f"Cimientos (concreto): Q {costo_cimientos:,.2f}")
print(f"Paredes (blocks): Q {costo_blocks:,.2f}")
print(f"Pintura paredes: Q {costo_pintura:,.2f}")
print(f"Azulejos baño: Q {costo_azulejos:,.2f}")
print("-" * 60)
print(f"COSTO TOTAL: Q {costo_total:,.2f}")
print(f"Costo por m²: Q {costo_total / area_m2:,.2f}")
print("=" * 60)
```

---

## Paso 3: Agregar Lógica (Condicionales)

### Verificación de costos contra presupuesto
```python
# Presupuesto disponible
presupuesto_disponible = 50000  # Q máximo

if costo_total > presupuesto_disponible:
    diferencia = costo_total - presupuesto_disponible
    print(f"\n⚠️  EXCEDE PRESUPUESTO en Q {diferencia:,.2f}")
    print("Necesitas reducir área o cambiar materiales.")
else:
    sobrante = presupuesto_disponible - costo_total
    print(f"\n✓ DENTRO DE PRESUPUESTO")
    print(f"Sobrante: Q {sobrante:,.2f}")
```

### Seleccionar acabados según presupuesto
```python
presupuesto = 50000

# Calcular costo base (sin acabados)
costo_base = costo_cimientos + costo_blocks

# Verificar qué acabados puedo agregar
presupuesto_acabados = presupuesto - costo_base

if presupuesto_acabados > 5000:
    print("✓ Puedo hacer pintura y azulejos de calidad")
    acabado_nivel = "Premium"
elif presupuesto_acabados > 2000:
    print("✓ Puedo hacer pintura básica y azulejos sencillos")
    acabado_nivel = "Medio"
else:
    print("⚠️  Solo presupuesto para estructura básica")
    acabado_nivel = "Económico"

print(f"Nivel de acabados: {acabado_nivel}")
```

---

## Paso 4: Múltiples Unidades (Ciclos)

### Tabla de costos para diferentes áreas
```python
print("\nTABLA: Costo Total vs Área de Casa")
print("-" * 50)
print(f"{'Área (m²)':^15} | {'Costo Total (Q)':^30}")
print("-" * 50)

for area in range(50, 201, 10):  # Áreas de 50 a 200 m² en pasos de 10
    # Recalcular perímetro aproximado (asumiendo casa cuadrada)
    lado = (area) ** 0.5
    perim = 4 * lado
    
    # Recalcular costos
    vol_cim = perim * 0.8 * 0.4
    costo_cim = vol_cim * precio_concreto_m3
    
    area_par = perim * 2.8
    costo_par = area_par * (precio_block_m2 + precio_pintura_m2)
    
    costo_t = costo_cim + costo_par + (3 * precio_azulejo_m2)  # 3 m² de azulejos fijos
    
    print(f"{area:^15} | Q {costo_t:^28,.2f}")

print("-" * 50)
```

---

## Paso 5: El Flujo Completo

```python
# ===== PRESUPUESTO CASA - PROGRAMA COMPLETO =====

print("╔" + "═" * 58 + "╗")
print("║" + " " * 15 + "CALCULADORA DE PRESUPUESTO - CASA" + " " * 10 + "║")
print("╚" + "═" * 58 + "╝")

# Entrada de datos
area_m2 = 120
perimetro_m = 44
presupuesto_maximo = 60000

# Precios (Q)
precio_concreto = 1500
precio_block = 80
precio_pintura = 25
precio_azulejo = 150

# Cálculos
print("\n📐 CÁLCULOS:")
volumen_cimientos = perimetro_m * 0.8 * 0.4
costo_cimientos = volumen_cimientos * precio_concreto

area_paredes = perimetro_m * 2.8
costo_blocks = area_paredes * precio_block
costo_pintura = area_paredes * precio_pintura

area_bano = 3
costo_azulejos = area_bano * precio_azulejo

costo_total = costo_cimientos + costo_blocks + costo_pintura + costo_azulejos

# Resultados
print(f"Cimientos: Q {costo_cimientos:,.2f}")
print(f"Blocks: Q {costo_blocks:,.2f}")
print(f"Pintura: Q {costo_pintura:,.2f}")
print(f"Azulejos: Q {costo_azulejos:,.2f}")

# Verificación
print("\n✓ RESUMEN:")
print(f"Costo total: Q {costo_total:,.2f}")
print(f"Presupuesto: Q {presupuesto_maximo:,.2f}")

if costo_total <= presupuesto_maximo:
    print(f"Estado: ✓ APROBADO (Sobrante: Q {presupuesto_maximo - costo_total:,.2f})")
else:
    print(f"Estado: ✗ RECHAZADO (Excede: Q {costo_total - presupuesto_maximo:,.2f})")

print(f"Costo/m²: Q {costo_total / area_m2:,.2f}")
```

---

## Estrategia para el Examen

**Cuando veas un problema complejo:**

1. **Lee todo el problema** (2 minutos)
2. **Identifica variables** (¿qué datos te dan? ¿qué necesito calcular?)
3. **Dibuja un diagrama** (entrada → proceso → salida)
4. **Escribe comentarios** antes de código (seudocódigo)
5. **Código simple primero**, luego mejora
6. **Prueba** con números pequeños

**No intentes "programar brillante". Intenta "programar correcto".**

Ejemplo de template para examen:

```python
# ===== 1. ENTRADA =====
# (aquí van los datos)

# ===== 2. CÁLCULOS =====
# (aquí va la lógica)

# ===== 3. SALIDA =====
# (aquí va lo que imprimes)
```

---

## Tres Problemas de Muestra para Practicar

### Problema 1: Volumen de Concreto
Se va a fundir una losa de 10m × 8m × 0.15m. Precio del concreto es Q1500/m³. Calcular costo total.

### Problema 2: Cantidad de Blocks
Un muro de 20m de largo debe tener bloques de 20cm × 20cm. ¿Cuántos bloques se necesitan? (Calcular para altura de 3m)

### Problema 3: Presupuesto Completo
Casa de 100 m²:
- Cimientos: 40 m perímetro × 0.8 m prof × 0.4 m ancho = ? m³ concreto. Q1500/m³
- Paredes: 40 m perímetro × 2.8 m alto. Q80/m² blocks + Q25/m² pintura
- Azulejos: 3 m². Q150/m²
- Presupuesto: Q50,000
¿Cumple? ¿Qué sobra?

---

## Próxima Semana

**Semana 10:** Funciones - Convertir tus cálculos en "fórmulas reutilizables"
