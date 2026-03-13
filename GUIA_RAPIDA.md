# Guía Rápida: Cómo Usar Este Curso

## Estructura de Carpetas

```
Fundamentos de Programacion/
├── Semana_01_Estructura_de_la_Computadora/
├── Semana_02_Introduccion_a_los_Algoritmos/
├── Semana_03_Variables_Tipos_de_Datos_y_Expresiones/
├── Semana_04_Booleanos_Logica_y_Practica_Algoritmica/
├── Semana_05_Resolucion_de_Problemas_y_Programacion_Secuencial/
├── Semana_06_Estructuras_Condicionales/
├── Semana_07_Ciclo_While_y_Repeticion/
├── Semana_08_Ciclo_For_y_Practica_Combinada/
├── RESUMEN_CONTENIDO.md
└── GUIA_RAPIDA.md (este archivo)
```

## Archivos en Cada Semana

```
SemanaXX_Tema/
├── lecture_a.md           ← Contenido clase 1 (leer primero)
├── lecture_b.md           ← Contenido clase 2
├── slides_a.md            ← Diapositivas clase 1
├── slides_b.md            ← Diapositivas clase 2
├── retos/
│   ├── reto_clase_a.md    ← Ejercicio para clase 1
│   └── reto_clase_b.md    ← Ejercicio para clase 2
├── live_coding/
│   ├── clase_a_live.py    ← Demo código clase 1
│   └── clase_b_live.py    ← Demo código clase 2
├── ejemplos/
│   ├── 01_*.py            ← Ejemplo 1 (completamente ejecutable)
│   ├── 02_*.py            ← Ejemplo 2
│   ├── 03_*.py            ← Ejemplo 3
│   └── 04_*.py            ← Ejemplo 4
├── diagramas/
│   └── *.mmd              ← Diagrama Mermaid
└── resources/             ← Recursos adicionales
```

## Cómo Ejecutar Archivos Python

### Opción 1: Terminal/CMD
```bash
cd /ruta/a/SemanaXX_Tema/ejemplos
python 01_hola_ingeniero.py
```

### Opción 2: IDE (Recomendado para clase)
- VS Code
- PyCharm
- Thonny (más fácil para principiantes)

## Cómo Estructurar una Clase

### Clase A (Primera clase de la semana)

1. **Introducción (5 min)**
   - Leer: lecture_a.md
   - Mostrar: slides_a.md

2. **Ejemplo de Motivación (10 min)**
   - Ejecutar: live_coding/clase_a_live.py
   - Explicar paso a paso

3. **Ejemplos (15 min)**
   - Ejecutar: ejemplos/01_*.py, 02_*.py
   - Modificar valores y mostrar cambios

4. **Reto en Clase (20 min)**
   - Estudiar: retos/reto_clase_a.md
   - Estudiantes intentan
   - Mostrar solución

5. **Cierre (5 min)**
   - Resumir conceptos clave
   - Preguntas

### Clase B (Segunda clase de la semana)

Mismo proceso, pero con:
- lecture_b.md
- slides_b.md
- live_coding/clase_b_live.py
- ejemplos/03_*.py, 04_*.py
- retos/reto_clase_b.md

## Ejemplos de Prueba Rápida

### Verificar Python está instalado
```bash
python --version
# Debe mostrar Python 3.7+
```

### Ejecutar primer ejemplo
```bash
cd "/sessions/blissful-friendly-shannon/mnt/College/Fundamentos de Programacion/Semana_01_Estructura_de_la_Computadora/ejemplos"
python 01_hola_ingeniero.py
```

**Output esperado:**
```
Hola Ingeniero Civil

--- CÁLCULO DE ÁREA ---
Largo: 10 m
Ancho: 15 m
Área total: 150 m²

--- CÁLCULO CON DECIMALES ---
Habitación 2: 12.5 m × 18.75 m = 234.38 m²

Área total de ambas habitaciones: 384.38 m²

==================================================
REPORTE DE PROYECTO
==================================================
Habitación 1: 150.00 m²
Habitación 2: 234.38 m²
TOTAL: 384.38 m²
==================================================
```

## Archivos .py Listos para Usar

Todos los archivos Python en `ejemplos/` y `live_coding/` son:
- ✓ **Completamente ejecutables**
- ✓ Incluyen entrada interactiva (input())
- ✓ Comentados en español
- ✓ Contexto civil real
- ✓ Formato profesional

**No necesitan modificación para usarlos en clase.**

## Temas por Semana

| Semana | Tema | Concepto Clave |
|---|---|---|
| 1 | Estructura Computadora | CPU/RAM/Storage + print() |
| 2 | Algoritmos | Pasos en orden + pseudocódigo |
| 3 | Variables y Tipos | int, float, str, bool |
| 4 | Booleanos y Lógica | True/False, if/elif/else |
| 5 | Resolución de Problemas | Metodología Pólya |
| 6 | Condicionales Avanzadas | Anidamiento, aplicaciones reales |
| 7 | Ciclo While | Repetición con condición |
| 8 | Ciclo For | Repetición N veces |

## Aplicaciones de Ingeniería Cubiertas

- Cálculo de áreas y volúmenes
- Diseño de mezcla de concreto
- Presupuestos y costos
- Verificación de carga
- Clasificación de suelos
- Zonas sísmicas
- Control de calidad
- Conversión de unidades
- Salud y seguridad

## Datos de Referencia Incluidos

### Concreto
- f'c mínimo: 210 kg/cm² (norma Guatemala)
- Densidad: 2400 kg/m³
- Acero: 15 kg/m² típico en losas

### Terreno
- Densidad suelo: 1800 kg/m³
- Pendiente máxima: 30%

### Conversiones
- 1 pie = 0.3048 m
- 1 acre = 4046.86 m²
- 1 tonelada = 1000 kg

### Costos Típicos (Q = Quetzales)
- Concreto: Q 2,500 - 3,500 /m³
- Acero: Q 15 - 25 /kg
- Mano de obra: Q 150 - 250 /m²

## Contenido Progresivo

**Fácil** (Semana 1-2)
- Qué es Python, primeros pasos
- Conceptos de algoritmos

**Moderado** (Semana 3-4)
- Variables, tipos de datos
- Decisiones (if/elif/else)

**Intermedio** (Semana 5-6)
- Resolución de problemas
- Aplicaciones reales en construcción

**Avanzado** (Semana 7-8)
- Ciclos (while, for)
- Programación más compleja

## Requisitos Previos

- Ninguno (cero experiencia en programación)
- Acceso a Python 3.7+
- Editor de texto o IDE

## Recomendaciones para Enseñanza

1. **Mostrar el concepto**
   - Use slide de la semana
   - Explique con analogía ingenieril

2. **Demostración en vivo**
   - Use archivo live_coding
   - Cambie valores y muestre resultados

3. **Estudiantes experimentan**
   - Ejecuten ejemplos
   - Modifiquen y vean qué pasa

4. **Reto**
   - Intenten resolver reto_clase
   - Entreguen código al final

5. **Reflexión**
   - "¿Cuánto tiempo te habría tomado sin Python?"
   - "¿Qué pasaría si tuvieras 100 fundaciones?"

## Problemas Comunes

### "No tengo Python"
→ Instala desde www.python.org (es gratis)

### "Mi código no corre"
→ Verifica la indentación (sangría)
→ Verifica que escribas correctamente los nombres

### "Obtengo números muy largos"
→ Usa formato: `f"{variable:.2f}"`

### "No entiendo dónde poner el código"
→ Copia de los archivos live_coding
→ O sigue las instrucciones en retos

## Próximos Pasos (Después de Semana 8)

- Funciones (reutilizar código)
- Listas y diccionarios (datos complejos)
- Archivos (guardar y leer datos)
- Gráficos (visualizar resultados)
- Proyecto final integrador

---

**Nota:** Todo el material está listo para usar. Solo necesitas:
1. Navegar a la carpeta correcta
2. Abrir el archivo .md con un editor
3. Ejecutar el .py con Python

¡Listo para enseñar! 🚀

