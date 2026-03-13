# Índice Completo - Fundamentos de Programación 1 (Civil Edition)

## Navegación Rápida

### DOCUMENTOS PRINCIPALES
1. **README_PROYECTO.txt** - Resumen de todo el proyecto
2. **HERRAMIENTAS_CIVIL.md** - 10 herramientas recomendadas
3. **PROYECTO_COMPLETADO.md** - Detalles de cada semana
4. **INDICE_COMPLETO.md** - Este archivo

---

## SEMANA 09: Repaso y Segunda Evaluación Parcial
**Ruta:** `Semana_09_Repaso_y_Segunda_Evaluacion_Parcial/`

### Para Leer (Estudiante)
- `lecture_a.md` - Variables, condicionales, while, for (20 min)
- `lecture_b.md` - Descomponer problemas (15 min)

### Para Ejecutar (Profesor/Estudiante)
- `live_coding/clase_a_live.py` - 5 mini-programas civiles
- `live_coding/clase_b_live.py` - 5 programas con errores para corregir
- `ejemplos/01_repaso_completo_civil.py` - Programa único que usa todo

### Para Resolver (Estudiante)
- `retos/reto_clase_a.md` - 5 mini-retos (15 min c/u)
- `retos/reto_clase_b.md` - Encontrar y corregir errores

### Para Presentar (Profesor)
- `slides_a.md`, `slides_b.md`
- `diagramas/mapa_conceptual_civil.mmd` - Abre en mermaid.live

---

## SEMANA 10: Funciones y Abstracción
**Ruta:** `Semana_10_Funciones_y_Abstraccion/`

### Conceptos Clave
- Funciones = fórmulas reutilizables
- Parámetros y return
- Docstrings profesionales
- Biblioteca de funciones

### Archivos Principales
- `lecture_a.md` - Introducción a funciones (antes/después)
- `lecture_b.md` - Funciones avanzadas (scope, jerarquía)
- `live_coding/clase_a_live.py` - De repetición a función (transformación EN VIVO)
- `live_coding/clase_b_live.py` - Biblioteca de funciones civiles
- `ejemplos/02_biblioteca_formulas.py` - 20+ funciones base

---

## SEMANA 11: Pequeña Escala con Funciones
**Ruta:** `Semana_11_Problemas_de_Pequena_Escala_con_Funciones/`

### Proyectos
1. Calculadora de Muros (block + mortero)
2. Calculadora de Cuarto (piso, paredes, techo)
3. Sistema de múltiples columnas

### Para Implementar
- `retos/reto_clase_a.md` - Calculadora de muros
- `retos/reto_clase_b.md` - Calculadora de columnas
- `ejemplos/01_calculadora_muros.py` - Sistema completo

---

## SEMANA 12: Diseño Top-Down
**Ruta:** `Semana_12_Diseno_Top_Down/`

### Estrategia Top-Down
```
Problema Grande
  ↓
NIVEL 1: Función Principal
  ↓
NIVEL 2: Funciones de Partidas
  ↓
NIVEL 3: Funciones Geométricas
  ↓
NIVEL 4: Operaciones Básicas
```

### Archivos
- `lecture_a.md` - Estrategia y descomposición
- `lecture_b.md` - Skeleton + implementación
- `ejemplos/01_topdown_presupuesto_casa.py` - Presupuesto top-down

---

## SEMANA 13: Diseño Bottom-Up
**Ruta:** `Semana_13_Diseno_Bottom_Up/`

### Estrategia Bottom-Up
```
Funciones Atómicas (pequeñas)
  ↓
Combina en Funciones Medianas
  ↓
Combina en Funciones Grandes
  ↓
Sistema Completo (Reutilizable)
```

### Archivos
- `lecture_a.md` - Caja de herramientas
- `lecture_b.md` - Comparación Top vs Bottom
- `ejemplos/01_toolkit_ingenieria.py` - 15+ funciones base

---

## SEMANA 14: Mediana Escala Parte 1 (Análisis)
**Ruta:** `Semana_14_Problemas_de_Mediana_Escala_Parte1/`

### Proyecto: Estimador de Costos
Analizar qué entra, qué se calcula, qué sale.

### Archivos
- `lecture_a.md` - Análisis del problema
- `lecture_b.md` - Diseño + primeras funciones
- `ejemplos/01_estimador_analisis.py` - Análisis + NIVEL 3-2

---

## SEMANA 15: Mediana Escala Parte 2 (Implementación)
**Ruta:** `Semana_15_Problemas_de_Mediana_Escala_Parte2/`

### Proyecto: Estimador Completo
Implementar todas las partidas, validación, reportes.

### Archivos
- `lecture_a.md` - Implementar partida por partida
- `lecture_b.md` - Validación + reportes profesionales
- Retos para implementar el sistema completo

---

## SEMANA 16: Presentación Final
**Ruta:** `Semana_16_Presentacion_Proyecto_Final/`

### Contenido
- Cómo presentar un programa profesionalmente
- Reflexión: Semana 1 vs Semana 16
- Habilidades adquiridas

### Retos
- `reto_clase_a.md` - Ensayo general (8 minutos)
- `reto_clase_b.md` - Reflexión escrita

---

## Flujo de Clase Recomendado (Por Semana)

### LUNES - CLASE A (90 minutos)
1. Leer `lecture_a.md` (15 min) 
2. Ejecutar `live_coding/clase_a_live.py` (30 min)
3. Mostrar `slides_a.md` (15 min)
4. Asignar `reto_clase_a.md` (30 min) - Estudiantes resuelven

### MIÉRCOLES - CLASE B (90 minutos)
1. Revisar soluciones reto A (15 min)
2. Ejecutar `live_coding/clase_b_live.py` (30 min)
3. Mostrar `slides_b.md` (15 min)
4. Asignar `reto_clase_b.md` (30 min) - Estudiantes resuelven

### EN CASA (2-3 horas)
1. Leer `lecture_a.md` y `lecture_b.md` (30 min)
2. Ejecutar `ejemplos/0X.py` - cambiar números (30 min)
3. Hacer retos (60 min)
4. Experimenta en repl.it o Thonny (30 min)

---

## Cómo Ejecutar los Archivos Python

### Opción 1: Terminal/CMD
```bash
python "ruta/al/archivo.py"
```

### Opción 2: Thonny (Recomendado para aprender)
1. Descargar thonny.org
2. File → Open → seleccionar archivo .py
3. Botón Play (▶)
4. Ver variables en panel derecho

### Opción 3: Repl.it (Online, sin instalar)
1. Ir a replit.com
2. Crear nuevo proyecto Python
3. Copiar/pegar código
4. Ejecutar

### Opción 4: Python Tutor (Visualizar paso a paso)
1. pythontutor.com
2. Copiar código
3. Visualize
4. Step forward/backward para ver qué cambia

---

## Contenido por Concepto Python

### VARIABLES Y TIPOS
- Semana 09: lecture_a.md
- Semana 10: ejemplos/02_biblioteca_formulas.py

### CONDICIONALES
- Semana 09: lecture_a.md (if/elif/else)
- Semana 11: ejemplos/01_calculadora_muros.py

### CICLOS
- Semana 09: lecture_a.md (while, for)
- Semana 11: live_coding/clase_b_live.py (tablas)

### FUNCIONES
- Semana 10: lecture_a.md (introducción)
- Semana 10: lecture_b.md (avanzado)
- Semana 10: ejemplos/02_biblioteca_formulas.py (biblioteca)

### FUNCIONES COMPLEJAS
- Semana 11: ejemplos/01_calculadora_muros.py
- Semana 12: ejemplos/01_topdown_presupuesto_casa.py
- Semana 13: ejemplos/01_toolkit_ingenieria.py

### DICCIONARIOS
- Semana 11: reto_clase_b.md
- Semana 15: lecture_b.md (reportes)

---

## Problemas de Ingeniería por Semana

| Semana | Problema | Cálculo | Función |
|--------|----------|---------|---------|
| 09 | Volumen columna | V = A × h | volumen_columna() |
| 09 | Especificación f'c | if fc ≥ 210 | resistencia_cumple() |
| 09 | Presupuesto 5 materiales | suma con while | presupuesto_total() |
| 09 | Tabla cargas/profundidad | for + rango | generar_tabla() |
| 10 | Área círculo/rectángulo | A = π·r² ó A = b×h | area_*() |
| 10 | Biblioteca completa | 20+ funciones | See biblioteca |
| 11 | Presupuesto muros | bloques + mortero | costo_muro() |
| 11 | Presupuesto cuartos | piso + paredes + techo | costo_materiales() |
| 12 | Casa top-down | descomponer | presupuesto_casa() |
| 13 | Casa bottom-up | combinar herramientas | toolkit |
| 14 | Estimador análisis | especificar partidas | data structures |
| 15 | Estimador completo | 6 partidas + reportes | estimador_costo_casa() |
| 16 | Presentación | demostración | tu proyecto final |

---

## Preguntas Frecuentes

### ¿Por dónde empiezo?
Respuesta: Semana 09, lecture_a.md. Son solo 20 minutos.

### ¿Necesito instalar Python?
Respuesta: No. Puedes usar repl.it en el navegador. Pero Thonny es mejor para aprender.

### ¿Qué pasa si un programa da error?
Respuesta: Copia a Python Tutor (pythontutor.com) y visualiza línea por línea.

### ¿Cómo cambio los números?
Respuesta: Abre el archivo .py, busca números (ej: area_m2 = 100), cambia, ejecuta de nuevo.

### ¿Dónde está la solución del reto?
Respuesta: Se proporciona durante clase. Si la necesitas, revisa `ejemplos/0X.py`.

### ¿Puedo usar esto en mi proyecto real?
Respuesta: SÍ. El código está diseñado para ser profesional y usable.

---

## Recursos Externos

### HERRAMIENTAS
- Python: python.org
- Thonny: thonny.org
- VS Code: code.visualstudio.com
- Repl.it: replit.com

### LEARNING
- Python Tutor: pythontutor.com
- Mermaid Live: mermaid.live
- Real Python: realpython.com (inglés)

### CIENCIA/INGENIERÍA
- NumPy: numpy.org (próximas semanas)
- Pandas: pandas.pydata.org (próximas semanas)
- SciPy: scipy.org (análisis avanzado)

---

## Versiones y Actualizaciones

**VERSIÓN:** 1.0 Completa (Marzo 2026)

**PRÓXIMAS MEJORAS:**
- Videos demostrando cada concepto
- Más problemas civiles específicos
- Integración con Excel
- Interfaz gráfica (tkinter)

---

## Agradecimientos

Este material fue creado con el objetivo de hacer la programación accesible y relevante para ingenieros civiles.

Cada ejemplo es una respuesta a: **"¿Por qué Python es útil para MI carrera?"**

**Respuesta:** Porque automatiza horas de trabajo manual y reduce errores.

---

**VERSIÓN:** 1.0 COMPLETA  
**ESTADO:** Listo para usar  
**ÚLTIMA ACTUALIZACIÓN:** Marzo 2026  
**MANTENIMIENTO:** Actualizar precios de mercado cada semestre
