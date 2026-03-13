# Diapositivas - Semana 09 Clase B: Descomposición y Pre-Examen

## Diapositiva 1: Portada Clase B
```
┌─────────────────────────────────────────────────┐
│    SEMANA 09 - CLASE B: PRE-EXAMEN              │
│                                                 │
│    Descomponer un Problema Complejo             │
│    en Partes Pequeñas que Entiendas             │
└─────────────────────────────────────────────────┘
```

## Diapositiva 2: La Estrategia del Ingeniero
```
PROBLEMA COMPLEJO:
"Presupuesto de una casa"

ESTRATEGIA INGENIERIL:
  1. Entiende QIENES son los datos (entrada)
  2. Descompón en PARTES (cimientos, paredes, etc.)
  3. Calcula CADA PARTE por separado
  4. SUMA los resultados

Este es el mismo proceso que un ingeniero civil
usa para diseñar un edificio entero.
```

## Diapositiva 3: Entrada → Proceso → Salida
```
┌──────────────┐
│   ENTRADA    │
│  100 m²      │
│  40 m perímetro
│  Q 50,000 presupuesto
└──────┬───────┘
       │
       ↓
┌──────────────┐
│   PROCESO    │
│  • Cimientos │
│  • Paredes   │
│  • Pintura   │
│  • Azulejos  │
└──────┬───────┘
       │
       ↓
┌──────────────┐
│   SALIDA     │
│  Costo total │
│  Q 45,000    │
│  Estado: OK  │
└──────────────┘
```

## Diapositiva 4: Datos Intermedios - Cimientos
```
CIMIENTO (base de la estructura)

Fórmula:  Volumen = Perímetro × Profundidad × Ancho
          Costo = Volumen × PrecioConcreto

Ejemplo:
Perímetro: 40 m
Profundidad: 0.8 m (estándar)
Ancho: 0.4 m (estándar)

Volumen = 40 × 0.8 × 0.4 = 12.8 m³
Costo = 12.8 × Q1500 = Q 19,200
```

## Diapositiva 5: Datos Intermedios - Paredes
```
PAREDES (estructura vertical)

Fórmula:  Área = Perímetro × Altura
          Costo_Blocks = Área × Precio/m²
          Costo_Pintura = Área × Precio/m²

Ejemplo:
Perímetro: 40 m
Altura: 2.8 m

Área = 40 × 2.8 = 112 m²
Costo_Blocks = 112 × Q80 = Q 8,960
Costo_Pintura = 112 × Q25 = Q 2,800
```

## Diapositiva 6: Datos Intermedios - Azulejos
```
AZULEJOS (acabado baño/cocina)

Área baño: 2 m × 1.5 m = 3 m²
Precio: Q150/m²
Costo = 3 × Q150 = Q 450
```

## Diapositiva 7: Código - Entrada
```python
# ENTRADA (datos que te da el problema)
area_m2 = 100
perimetro_m = 40
presupuesto_maximo = 50000

# PRECIOS (fijos, del mercado)
precio_concreto = 1500    # Q/m³
precio_block = 80         # Q/m²
precio_pintura = 25       # Q/m²
precio_azulejo = 150      # Q/m²
```

## Diapositiva 8: Código - Cálculos Intermedios
```python
# CIMIENTOS
volumen_cimientos = 40 * 0.8 * 0.4
costo_cimientos = volumen_cimientos * precio_concreto

# PAREDES
area_paredes = 40 * 2.8
costo_blocks = area_paredes * precio_block
costo_pintura = area_paredes * precio_pintura

# AZULEJOS
area_bano = 3
costo_azulejos = area_bano * precio_azulejo
```

## Diapositiva 9: Código - Suma Final
```python
# SUMA TOTAL
costo_total = (costo_cimientos +
               costo_blocks +
               costo_pintura +
               costo_azulejos)

print(f"Costo total: Q {costo_total:,.2f}")
```

## Diapositiva 10: Código - Verificación
```python
# VERIFICACIÓN: ¿Cumple presupuesto?
if costo_total <= presupuesto_maximo:
    sobrante = presupuesto_maximo - costo_total
    print(f"✓ APROBADO. Sobrante: Q {sobrante}")
else:
    exceso = costo_total - presupuesto_maximo
    print(f"✗ RECHAZADO. Exceso: Q {exceso}")
```

## Diapositiva 11: Estrategia para el Examen
```
CUANDO VEAS UN PROBLEMA:

1. LEE TODO (2 minutos)
   ¿Qué datos me dan? ¿Qué debo calcular?

2. DIBUJA (1 minuto)
   Entrada → Proceso → Salida

3. COMENTA (2 minutos)
   Escribe los pasos en ESPAÑOL, SIN código

4. CÓDIGO (5 minutos)
   Traduce los comentarios a Python

5. PRUEBA (2 minutos)
   Verifica que la respuesta tenga sentido
```

## Diapositiva 12: Errores Comunes
```
❌ "Voy a escribir todo de una vez"
   → Resultado: código confuso, errores

✓ "Voy a hacerlo paso a paso"
   → Resultado: código claro, fácil de revisar

❌ "¿Para qué comentarios? ¡Eso es perder tiempo!"
   → Resultado: te pierdes en tu propio código

✓ "Voy a escribir comentarios PRIMERO"
   → Resultado: el código es casi una traducción
```

## Diapositiva 13: Tabla de Costos (Con For)
```python
print("Costo para diferentes áreas:")
print("─" * 40)

for area in range(50, 201, 10):
    # Recalcular para cada área
    perim = 4 * (area ** 0.5)
    vol = perim * 0.8 * 0.4
    costo = vol * 1500 + perim * 2.8 * 105 + 450
    
    print(f"Área {area:3d} m² → Q {costo:,.2f}")
```

## Diapositiva 14: Tres Problemas de Práctica
```
PROBLEMA 1: Concreto para losa
10m × 8m × 0.15m
Precio: Q1500/m³
¿Costo total?

PROBLEMA 2: Bloques para muro
20m largo × 3m alto
Bloques: 20cm × 20cm
¿Cuántos bloques?

PROBLEMA 3: Presupuesto casa
Igual al ejemplo, pero con DIFERENTES números
```

## Diapositiva 15: Repaso Final
```
CONCEPTOS CLAVE PARA EL EXAMEN:

✓ Variables: guardar datos
✓ Tipos: números (int/float), texto (str)
✓ Operadores: + - * / ** %
✓ Condicionales: if/elif/else
✓ Ciclos: while y for
✓ Listas: guardar múltiples valores
✓ Funciones print(): mostrar resultados

PERO LO MÁS IMPORTANTE:
Entiende el PROBLEMA primero.
El código es solo la traducción.
```

## Diapositiva 16: ¡Buena Suerte!
```
Recuerda:
✓ Leer bien el problema
✓ Escribir comentarios primero
✓ Ir paso a paso
✓ Probar con números pequeños

TÚ PUEDES. ¡Ya saben Python!

Próxima semana: Semana 10 - Funciones
(Herramientas profesionales)
```
