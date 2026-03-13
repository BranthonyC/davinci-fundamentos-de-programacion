# Diapositivas - Semana 09 Clase A: Repaso Interactivo

## Diapositiva 1: Portada
```
┌─────────────────────────────────────────────────┐
│      SEMANA 09 - CLASE A: REPASO INTERACTIVO    │
│                                                 │
│    Python para Ingenieros Civiles Reales        │
│                                                 │
│    "De 20 minutos a mano → 10 segundos en      │
│     Python"                                     │
└─────────────────────────────────────────────────┘
```

## Diapositiva 2: Objetivos
- ✓ Repasar VARIABLES con un caso real de ingeniería civil
- ✓ Repasar CONDICIONALES para verificación de especificaciones
- ✓ Repasar CICLOS WHILE para acumulación de datos
- ✓ Repasar CICLOS FOR para generar tablas
- ✓ Entender que Python = herramienta para trabajar más rápido

## Diapositiva 3: Variables - Problema Real
```
COLUMNA DE CONCRETO
┌──────────────┐
│   30 cm      │ ← base
│   x          │
│   30 cm      │
├──────────────┤
│              │
│    3.2 m     │ ← altura
│    alto      │
│              │
└──────────────┘

A mano: 900 cm² × 320 cm = ... (15 minutos)
Python: area_cm2 = 30 ** 2  (1 segundo)
```

## Diapositiva 4: Variables - Código
```python
# Variables con UNIDADES claras
base_cm = 30
altura_cm = 320        # 3.2 m
densidad_concreto = 2400  # kg/m³

# Cálculos paso a paso
area_base = base_cm ** 2
print(f"Área base: {area_base} cm²")
# Output: Área base: 900 cm²
```

## Diapositiva 5: Condicionales - Verificación
```
ESPECIFICACIÓN: f'c ≥ 210 kg/cm²

┌─ Prueba: f'c = 245 kg/cm² ─┐
│ ¿245 ≥ 210?                │
│ SÍ → ✓ CUMPLE              │
└────────────────────────────┘

┌─ Prueba: f'c = 180 kg/cm² ─┐
│ ¿180 ≥ 210?                │
│ NO → ✗ RECHAZADO           │
└────────────────────────────┘
```

## Diapositiva 6: Condicionales - Código
```python
if fc_prueba >= 210:
    print("✓ CUMPLE")
else:
    print("✗ RECHAZADO")

# Múltiple: clasificación de suelo
if plasticidad < 7:
    tipo = "Arena"
elif plasticidad < 20:
    tipo = "Limo"
else:
    tipo = "Arcilla"
```

## Diapositiva 7: While - Acumulación
```
PRESUPUESTO DE 5 MATERIALES

Material 1: Q 1200  |  Total:  Q 1,200
Material 2: Q  850  |  Total:  Q 2,050
Material 3: Q 2100  |  Total:  Q 4,150
Material 4: Q  450  |  Total:  Q 4,600
Material 5: Q 1900  |  Total:  Q 6,500 ← Final

A mano: sumar 5 veces (tedioso)
While: acumular automáticamente
```

## Diapositiva 8: While - Código
```python
presupuesto = 0
indice = 0
materiales = [1200, 850, 2100, 450, 1900]

while indice < len(materiales):
    presupuesto += materiales[indice]
    indice += 1

print(f"Total: Q {presupuesto}")
```

## Diapositiva 9: For - Tablas de Datos
```
CARGA vs PROFUNDIDAD CIMENTACIÓN

Carga (T)  | Profundidad (m)
    5      |      1.0
    6      |      1.2
    7      |      1.4
   ...     |     ...
   15      |      3.0

A mano: 11 filas = 20 minutos
For: generar automáticamente
```

## Diapositiva 10: For - Código
```python
print("Carga | Profundidad")
for carga in range(5, 16):
    profundidad = 0.2 * carga
    print(f"{carga:>4} | {profundidad:>11.2f}")
```

## Diapositiva 11: Resumen - Conceptos
```
CONCEPTO    → USO EN INGENIERÍA
────────────────────────────────────
Variables   → Guardar medidas del proyecto
Condicionales → Verificar especificaciones
While       → Acumular cantidades
For         → Generar tablas de datos
```

## Diapositiva 12: Comparación Tiempo
```
TAREA: Presupuesto de 10 materiales

     CON LÁPIZ Y PAPEL
     ┌──────────────────┐
     │ ~20 minutos      │
     │ + errores        │
     │ + tomar apuntes  │
     └──────────────────┘

     CON PYTHON
     ┌──────────────────┐
     │ ~30 segundos     │
     │ cero errores     │
     │ resultados claros│
     └──────────────────┘
```

## Diapositiva 13: Próximas Semanas
```
Semana 09: REPASO (esta semana)
          ↓
Semana 10: FUNCIONES (fórmulas reutilizables)
          ↓
Semana 11-15: PROYECTOS (cosas reales)
          ↓
Semana 16: ¡Muestra tu estimador de costos!
```

## Diapositiva 14: Cierre
```
Hasta ahora:
✓ Guardas datos en variables
✓ Verificas condiciones
✓ Repites tareas (mientras y para)

Próximo: FUNCIONES
→ Reutilizar código
→ Proyectos más grandes
→ Código profesional
```
