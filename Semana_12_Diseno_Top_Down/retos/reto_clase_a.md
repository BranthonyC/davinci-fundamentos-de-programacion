# Retos Clase A - Semana 12: Descomponer Problema

## Tarea: Análisis del Sistema

**Problema a resolver:**
"Crear estimador de costos de construcción para una casa"

**Tu tarea:**
1. Identifica TODAS las partidas de obra necesarias
2. Para cada partida, ¿qué datos necesitas?
3. Dibuja la jerarquía de funciones (top-down)
4. Escribe solo los nombres y docstrings (skeleton)

**Respuesta esperada:**
```
presupuesto_casa(area, pisos, acabado)
├─ costo_cimientos()
├─ costo_columnas()
├─ costo_losas()
├─ costo_paredes()
└─ costo_acabados()
```

**Bonus:** Agrega nivel 3 (funciones geométricas que necesita cada nivel 2)
