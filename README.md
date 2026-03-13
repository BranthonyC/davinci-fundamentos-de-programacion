# Fundamentos de Programación 1
## Curso para Ingeniería Civil (1er año) - Guatemala

Bienvenido. Este es un curso completo de programación en Python diseñado específicamente para estudiantes de **primer año de Ingeniería Civil sin experiencia previa en programación**.

Objetivo: Mostrar que **Python ahorra tiempo y evita errores** en cálculos de ingeniería.

---

## Inicio Rápido

**Paso 1:** Lee el archivo que corresponde a esta semana

```bash
# Ejemplo para Semana 1, Clase A
cat "Semana_01_Estructura_de_la_Computadora/lecture_a.md"
```

**Paso 2:** Ejecuta el ejemplo

```bash
cd Semana_01_Estructura_de_la_Computadora/ejemplos
python 01_hola_ingeniero.py
```

**Paso 3:** Completa el reto

```bash
cat ../retos/reto_clase_a.md
```

---

## Estructura del Curso

### 8 Semanas, 16 Clases de 2 horas

| Semana | Tema | Concepto |
|--------|------|----------|
| 1 | Estructura de la Computadora | CPU/RAM + Python básico |
| 2 | Algoritmos | Pasos en orden + Pseudocódigo |
| 3 | Variables y Tipos | int, float, str, bool |
| 4 | Booleanos y Lógica | True/False + if/elif/else |
| 5 | Resolución de Problemas | Metodología Pólya |
| 6 | Condicionales Avanzadas | Anidamiento + aplicaciones |
| 7 | Ciclo While | Repetición indefinida |
| 8 | Ciclo For | Repetición N veces |

---

## Archivos por Semana

Cada carpeta `Semana_XX_*` contiene:

```
├── lecture_a.md              ← Contenido clase 1
├── lecture_b.md              ← Contenido clase 2
├── slides_a.md               ← Diapositivas clase 1
├── slides_b.md               ← Diapositivas clase 2
├── retos/
│   ├── reto_clase_a.md       ← Ejercicio clase 1
│   └── reto_clase_b.md       ← Ejercicio clase 2
├── live_coding/
│   ├── clase_a_live.py       ← Demo en vivo clase 1
│   └── clase_b_live.py       ← Demo en vivo clase 2
├── ejemplos/
│   ├── 01_*.py               ← Ejemplo ejecutable
│   ├── 02_*.py
│   ├── 03_*.py
│   └── 04_*.py
├── diagramas/
│   └── *.mmd                 ← Diagrama Mermaid
└── resources/                ← Recursos adicionales
```

---

## Documentación de Referencia

### Para Profesores
- **GUIA_RAPIDA.md** - Cómo estructurar una clase
- **RESUMEN_CONTENIDO.md** - Descripción de cada semana

### Para Estudiantes
- Cada archivo **lecture_a.md** y **lecture_b.md**
- Carpeta **ejemplos/** - código comentado
- Carpeta **retos/** - ejercicios con soluciones

---

## Características Clave

### Contexto 100% Civil

Todos los ejemplos usan aplicaciones reales:
- Cálculo de **concreto f'c** (210 kg/cm² norma Guatemala)
- Diseño de **presupuestos** de construcción
- **Zonas sísmicas** de Guatemala
- Verificación de **carga en columnas**
- Clasificación de **suelos**
- Conversión de **unidades** (pies ↔ metros)

### Pedagogía: "Manual vs Python"

Cada tema incluye:
- **Sin Python:** 3-5 minutos manualmente
- **Con Python:** 0.5 segundos + cero errores
- **Reflexión:** "¿Y si tuvieras 100 elementos?"

### Código Listo para Usar

- Todos los .py son **completamente ejecutables**
- Incluyen **entrada interactiva** (input())
- Formato **profesional** (tablas, reportes)
- Comentados en **español**

---

## Ejemplo: Semana 1

### Problema Real
Calcular volumen de **50 columnas de concreto** diferentes.

### Sin Python
```
Toma calculadora, multiplica (π × r² × h)
Repite 50 veces
Tiempo: ~30 minutos
Riesgo de error: ALTO
```

### Con Python
```python
for columna in columnas:
    volumen = math.pi * (radio**2) * altura
    print(f"Volumen: {volumen:.4f} m³")
```
```
Tiempo: 0.5 segundos
Riesgo de error: CERO
```

**El "aha moment" de los estudiantes: "¡Eso es exactamente lo que hice por 30 minutos!"**

---

## Requisitos Técnicos

- Python 3.7 o superior (gratis)
- Editor de texto o IDE (VS Code, Thonny, PyCharm)
- Terminal/CMD
- Acceso a internet (opcional: para diagramas Mermaid)

### Instalar Python

```bash
# Windows
Descargar de www.python.org

# Mac
brew install python3

# Linux
sudo apt-get install python3
```

### Verificar instalación
```bash
python --version
# Debe mostrar Python 3.7+
```

---

## Cómo Usar Este Material

### Opción 1: Profesor en Clase

1. Lee `lecture_a.md` (5 minutos)
2. Proyecta `slides_a.md` (10 minutos)
3. Ejecuta `live_coding/clase_a_live.py` (10 minutos)
4. Estudiantes corren `ejemplos/01_*.py` (10 minutos)
5. Reto: `retos/reto_clase_a.md` (20 minutos)
6. Cierre y reflexión (5 minutos)

**Total: 60 minutos para una clase de 2 horas**

### Opción 2: Estudiante Autodidacta

1. Lee lecture
2. Ejecuta ejemplos
3. Intenta resolver reto
4. Compara con solución en el reto

### Opción 3: Referencia Rápida

- Necesitas recordar cómo usar `if/else`? 
  → Ve a `Semana_04/lecture_b.md`
- Necesitas un ejemplo de ciclo `for`?
  → Ve a `Semana_08/ejemplos/01_tabla_vigas.py`

---

## Ejemplo de Ejecución

```bash
$ cd Semana_01_Estructura_de_la_Computadora/ejemplos
$ python 01_hola_ingeniero.py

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

---

## Datos de Referencia Incluidos

| Concepto | Valor | Norma |
|----------|-------|-------|
| f'c mínimo concreto | 210 kg/cm² | Guatemala |
| Densidad concreto | 2400 kg/m³ | Estándar |
| Acero en losas | 15 kg/m² | Típico |
| 1 pie | 0.3048 m | Internacional |
| 1 acre | 4046.86 m² | Internacional |
| Factor de seguridad columna | 1.5 | Mínimo |

---

## Progresión de Aprendizaje

```
SEMANAS 1-2: Fundamentos
  ↓
  (Qué es Python, algoritmos)

SEMANAS 3-4: Datos y Decisiones
  ↓
  (Variables, tipos, booleanos, if/else)

SEMANAS 5-6: Problemas Reales
  ↓
  (Metodología Pólya, aplicaciones civiles)

SEMANAS 7-8: Automatización
  ↓
  (Ciclos while/for, programas complejos)

PRÓXIMO: Funciones, Listas, Archivos, Gráficos
```

---

## Problemas Comunes y Soluciones

### "¿Cómo instalo Python?"
Ver sección **Requisitos Técnicos** arriba.

### "Mi código dice `IndentationError`"
La sangría (espacios) es crítica. En Python:
```python
if True:
    print("OK")        ← Con sangría (4 espacios)
else:
    print("OK")        ← Con sangría
```

### "¿Dónde pongo el código?"
Copia de los ejemplos o live_coding. Luego modifica.

### "¿Por qué obtengo números largos?"
Usa formato: `f"{numero:.2f}"`

---

## Contacto y Soporte

Este material fue creado específicamente para:
- Estudiantes de 1er año sin experiencia
- Ingeniería Civil
- Guatemala (contexto local)

Última actualización: Marzo 2026

---

## Próximos Pasos (Después de Semana 8)

- **Funciones:** Reutilizar código
- **Listas:** Trabajar con múltiples datos
- **Diccionarios:** Datos estructurados
- **Archivos:** Guardar y leer datos
- **Gráficos:** Visualizar resultados con matplotlib
- **Proyecto Final Integrador**

---

## Licencia y Uso

Material educativo para uso en aula.
Libre de modificar y distribuir con atribución.

---

**¡Listo para empezar!**

Abre `Semana_01_Estructura_de_la_Computadora/lecture_a.md` para comenzar.

