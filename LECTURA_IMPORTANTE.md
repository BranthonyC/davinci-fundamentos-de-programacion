# Fundamentos de Programación 1 - IS24-FP1

## Universidad Da Vinci de Guatemala

### Información General

- **Docente:** Ing. Brandon Antony Chitay
- **Ciclo:** Primer semestre 2026
- **Créditos:** 4
- **Modalidad:** E-learning
- **Estructura:** 2 clases por semana (2 horas cada una) = 4 horas semanales
- **Lenguaje de Programación:** Python 3.x
- **Duración:** 16 semanas

### Repositorio Git

```bash
git clone git@github.com:BranthonyC/davinci-fundamentos-de-programacion.git
```

---

## Estructura del Curso

El curso se divide en 4 módulos principales a lo largo de 16 semanas:

### MÓDULO I: Fundamentos de Computación (Semana 1)
Aprenderás cómo funciona una computadora: hardware, software, sistemas operativos y lenguajes de programación.

### MÓDULO II: Algoritmos (Semanas 2-4)
Entenderás la diferencia entre algoritmos y programas, aprenderás variables, tipos de datos y operadores lógicos.

### MÓDULO III: Resolución de Problemas (Semanas 5-9)
Aplicarás condicionales (if/elif/else), ciclos (while/for) y la metodología de resolución de problemas de Polya.

### MÓDULO IV: Estrategias de Programación (Semanas 10-16)
Aprenderás funciones, abstracción, diseño Top-Down, Bottom-Up y resolverás problemas de mediana a gran escala.

---

## Evaluación

| Instrumento | Puntaje |
|-------------|---------|
| Foros + Prácticas + Proyecto Integrador | 40% |
| Evaluaciones Parciales (2) | 30% |
| Proyecto Final | 30% |

---

## Estructura de Cada Semana

Cada semana contiene:

1. **lecture_a.md** - Notas completas de Clase A (primera sesión, 2 horas)
   - Explicación teórica
   - Conceptos clave
   - Analogías y ejemplos

2. **slides_a.md** - 10 diapositivas para Clase A
   - Visual y conciso
   - Ideal para presentaciones

3. **lecture_b.md** - Notas completas de Clase B (segunda sesión, 2 horas)
   - Aplicación práctica
   - Ejercicios resueltos
   - Casos de estudio

4. **slides_b.md** - 10 diapositivas para Clase B

5. **resources/** - 3 archivos de recursos
   - Documentación de referencia
   - Guías rápidas
   - Tablas de consulta

6. **ejemplos/** - 2-4 programas Python ejecutables
   - Código completamente funcional
   - Comentado y explicado
   - Listo para ejecutar

---

## Cómo Usar Este Curso

### Para Estudiantes:

1. **Antes de clase:**
   - Lee lecture_a.md o lecture_b.md según sea
   - Revisa los recursos si es necesario

2. **Durante clase (virtual/sincrónica):**
   - Usa slides_a.md o slides_b.md
   - Ejecuta los ejemplos .py
   - Realiza los ejercicios propuestos

3. **Después de clase:**
   - Revisa los ejemplos y ejecútalos
   - Haz los ejercicios prácticos
   - Participa en los foros

### Para Docentes:

1. **Planificación:** Usa planning.md
2. **Clase:** Usa lecture_a.md/b.md y slides_a.md/b.md
3. **Recursos:** Comparte resources/
4. **Laboratorio:** Usa ejemplos/ para demostraciones

---

## Requisitos Previos

- Acceso a Python 3.6+
- Editor de código (VS Code, PyCharm Community, IDLE)
- Terminal/Línea de comandos
- Git (opcional para clonar repositorio)

### Instalación de Python:

**Windows:**
1. Descarga desde python.org
2. Ejecuta installer
3. MARCA "Add Python to PATH"

**macOS:**
```bash
brew install python3
```

**Linux:**
```bash
sudo apt install python3
```

**Sin instalar:** Usa Google Colab (colab.research.google.com)

---

## Contenido Detallado

### Semana 1: Estructura de la Computadora
- Hardware (CPU, RAM, Almacenamiento)
- Software y Sistemas Operativos
- Lenguajes de Programación
- Compiladores vs Intérpretes
- Primer programa en Python

### Semana 2: Introducción a Algoritmos
- Qué es un algoritmo
- Pseudocódigo y Diagramas de Flujo
- El proceso de programación

### Semana 3: Variables y Tipos de Datos
- Variables en Python
- Tipos: int, float, str, bool
- Expresiones aritméticas
- F-strings para formato

### Semana 4: Booleanos y Lógica
- Operadores de comparación (==, !=, <, >, <=, >=)
- Operadores lógicos (and, or, not)
- Preparación para Primer Parcial

### Semana 5: Programación Secuencial
- Metodología de Polya
- Problemas del mundo real
- Entrada → Proceso → Salida

### Semana 6: Condicionales
- if, elif, else
- Condicionales anidados
- match-case (Python 3.10+)

### Semana 7: Ciclo while
- Repetición controlada
- Patrones: contador, acumulador
- Validación de entrada
- Peligro de infinitos loops

### Semana 8: Ciclo for
- Iteración con range()
- Iteración sobre secuencias
- Ciclos anidados
- break y continue

### Semana 9: Repaso y Evaluación
- Repaso Módulos I-III
- Segunda Evaluación Parcial

### Semana 10: Funciones
- Definición y parámetros
- Retorno de valores
- Scope de variables
- Documentación (docstrings)

### Semana 11: Pequeños Problemas con Funciones
- Diseño modular
- Mini-proyectos
- Reutilización de código

### Semana 12: Diseño Top-Down
- Descomposición de problemas
- De lo general a lo específico
- Refinamiento de pasos

### Semana 13: Diseño Bottom-Up
- De componentes a solución
- Construcción incremental
- Comparativa con Top-Down

### Semana 14-15: Problemas de Mediana Escala
- Análisis de problemas complejos
- Diseño de arquitectura
- Implementación y refinamiento

### Semana 16: Proyecto Final
- Presentación de competencias
- Demostración de habilidades
- Evaluación final

---

## Archivos por Semana

Cada directorio de semana tiene esta estructura:

```
Semana_XX/
├── lecture_a.md          (80-100 líneas, notas teóricas)
├── lecture_b.md          (80-100 líneas, notas prácticas)
├── slides_a.md           (10 diapositivas)
├── slides_b.md           (10 diapositivas)
├── resources/
│   ├── 01_tema1.md       (referencia rápida)
│   ├── 02_tema2.md       (resumen conceptos)
│   └── 03_tema3.md       (guía o tablas)
└── ejemplos/
    ├── 01_ejemplo1.py    (programa ejecutable)
    ├── 02_ejemplo2.py    (programa ejecutable)
    └── ...
```

---

## Tecnología

### Herramientas Recomendadas:

- **VS Code** (https://code.visualstudio.com/)
  - Extension: Python
  - Extension: Pylint

- **PyCharm Community Edition**
  - IDE profesional gratuito

- **Python IDLE**
  - Viene con Python
  - Básico pero funcional

- **Google Colab**
  - En línea, sin instalación
  - colab.research.google.com

---

## Convenciones de Código

### Nombres de Variables:

```python
# CORRECTO - snake_case
edad = 25
nombre_completo = "Juan García"
es_estudiante = True

# NO RECOMENDADO
e = 25
NC = "Juan García"
estudiante = True
```

### Comentarios:

```python
# Comentario corto

"""
Comentario largo
Explicación detallada
"""

def suma(a, b):
    """
    Suma dos números.
    
    Args:
        a: Primer número
        b: Segundo número
    
    Returns:
        int: La suma de a + b
    """
    return a + b
```

---

## Errores Comunes

1. **Confundir = con ==**
   ```python
   if x = 5:        # ERROR
   if x == 5:       # CORRECTO
   ```

2. **Olvidar convertir input()**
   ```python
   edad = input("Edad: ")  # Es str
   edad = int(input("Edad: "))  # Es int
   ```

3. **Indentación**
   ```python
   if x > 5:
   print(x)         # ERROR
   
   if x > 5:
       print(x)     # CORRECTO
   ```

4. **Ciclos infinitos**
   ```python
   x = 0
   while x < 10:
       print(x)
       # x nunca cambia - INFINITO
   ```

---

## Apoyo y Recursos

- **Foros del curso:** Participa activamente
- **Chat de soporte:** Docente disponible
- **Repositorio:** Clona para tener copia local
- **Documentación Python:** https://docs.python.org/

---

## Próximos Pasos

1. Instala Python 3.6+
2. Lee el planning.md (plan general)
3. Comienza con Semana 1
4. Ejecuta todos los ejemplos .py
5. Resuelve los ejercicios propuestos

---

## Contacto

**Ing. Brandon Antony Chitay**  
Docente de Fundamentos de Programación  
Universidad Da Vinci de Guatemala

---

## Fechas Importantes

- **Semana 4:** Primera Evaluación Parcial
- **Semana 9:** Segunda Evaluación Parcial
- **Semana 11:** Inicio Proyecto Único
- **Semana 16:** Presentación Proyecto Final

---

**Bienvenido al curso. ¡Que disfrutes aprendiendo a programar!**

