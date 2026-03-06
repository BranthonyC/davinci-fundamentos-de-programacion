# 🎯 Reto Clase B - El Code Review

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: VSCode / Thonny

## 📋 Descripción
Este reto enseña un skill MUY importante: **code review** (revisión de código).

El profesor presenta un programa COMPLETO pero IMPERFECTO. Contiene:
- Bugs lógicos (pequeños)
- Código duplicado
- Variables con malos nombres
- Validación insuficiente
- Comentarios faltantes

Los estudiantes, en clase:
1. Leen el código
2. Identifican PROBLEMAS
3. Sugieren SOLUCIONES
4. El profesor REFACTORIZA en vivo

Al final, el código es más limpio, mejor nombrado, más robusto. Los estudiantes aprenden que los PRIMEROS programas NO son perfectos. El refinamiento es parte del proceso.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Presenta el código "malo"
"Aquí está el sistema de registro FUNCIONANDO. Pero... ¿es BUEN código?"

Muestra el código:
```python
# Código CON problemas:
def calc_prom(x):  # Nombre terrible
    if len(x) == 0:
        return 0
    return sum(x) / len(x)

def generar_reporte(est):  # Duplicado de código
    p = calc_prom(list(est["cursos"].values())[0])  # Acceso incorrecto
    print("Nombre: " + est["nombre"])
    print("Promedio: " + str(p))  # Concatenación fea
    print("Nombre: " + est["nombre"])  # DUPLICADO
    if p >= 70:
        print("OK")
    else:
        print("NOT OK")
```

"¿Qué está mal aquí?"

### Paso 2: Identifica problemas con la clase
Los estudiantes sugieren:
- "calc_prom es confuso. ¿Qué es prom?"
- "generar_reporte duplica impresiones"
- "OK/NOT OK no es claro"
- "La lógica de calcular promedio está mal"

### Paso 3: Refactoriza cada problema

**Problema 1: Nombres claros**
```python
# ANTES:
def calc_prom(x):

# DESPUÉS:
def calcular_promedio(notas):
```

**Problema 2: Duplicación**
```python
# ANTES:
print("Nombre: " + est["nombre"])
# ... otros prints
print("Nombre: " + est["nombre"])

# DESPUÉS:
nombre = est["nombre"]
print(f"Nombre: {nombre}")
```

**Problema 3: Mejor formato**
```python
# ANTES:
print("Nombre: " + est["nombre"])

# DESPUÉS:
print(f"Nombre: {est['nombre']}")
```

**Problema 4: Mejor lógica**
```python
# ANTES:
def obtener_estado_incorrecto(est):
    promedios = []
    for curso in est["cursos"]:
        p = calc_prom(est["cursos"][curso])
        promedios.append(p)
    promedio_final = sum(promedios) / len(promedios)
    return "Aprobado" if promedio_final >= 70 else "No aprobado"

# DESPUÉS:
def obtener_estado(promedio):
    return "Aprobado" if promedio >= 70 else "Reprobado"

def calcular_promedio_estudiante(estudiante):
    promedios = [calcular_promedio(notas) 
                 for notas in estudiante["cursos"].values()]
    return sum(promedios) / len(promedios) if promedios else 0
```

### Paso 4: Refactoriza la función completa
```python
# VERSIÓN MEJORADA:
def mostrar_reporte_estudiante(estudiante):
    """Imprime un reporte limpio del estudiante"""
    
    # Calcular una vez
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    
    # Imprimir una sola vez, de forma clara
    print("\n" + "="*50)
    print("REPORTE DEL ESTUDIANTE")
    print("="*50)
    print(f"Nombre: {estudiante['nombre']}")
    print(f"Edad: {estudiante['edad']}")
    print(f"Matrícula: {estudiante['matricula']}")
    
    print("\nDetalle de cursos:")
    for curso, notas in estudiante["cursos"].items():
        promedio_curso = calcular_promedio(notas)
        print(f"  {curso}: {promedio_curso:.2f}")
    
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado: {estado}")
    print("="*50)
```

### Paso 5: Comparación antes/después
"Miren la diferencia:
- ANTES: Código confuso, duplicado, difícil de leer
- DESPUÉS: Código claro, sin duplicación, fácil de entender

¿Cuál es más fácil de mantener?"

### Paso 6: Reflexión
"Los buenos programadores escriben código MALO primero. Luego lo refinan. Esto es **refactoring**. Es completamente normal."

## 💻 Código Inicio (escribir en vivo)

```python
# ================================================================
# CÓDIGO ORIGINAL (CON PROBLEMAS)
# ================================================================

# PROBLEMA 1: Nombres confusos
def calc_p(n):
    if len(n) == 0:
        return 0
    return sum(n) / len(n)

# PROBLEMA 2: Duplicación de código
def gen_rep(e):
    print("===== REPORTE =====")
    print("Nombre: " + e["nombre"])
    print("Edad: " + str(e["edad"]))
    
    # Calcula promedio de forma complicada
    tots = []
    for c in e["cursos"]:
        tots.append(calc_p(e["cursos"][c]))
    
    prom = sum(tots) / len(tots)
    
    print("Nombre: " + e["nombre"])  # DUPLICADO
    print("Promedio: " + str(prom))
    
    # Problema 3: Evaluación poco clara
    if prom >= 70:
        print("ESTADO: OK")
    else:
        print("ESTADO: NO OK")


# ================================================================
# CÓDIGO REFACTORIZADO (MEJORADO)
# ================================================================

def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def calcular_promedio_estudiante(estudiante):
    """Calcula el promedio general del estudiante"""
    promedios = [calcular_promedio(notas) 
                 for notas in estudiante["cursos"].values()]
    
    return sum(promedios) / len(promedios) if promedios else 0


def obtener_estado(promedio):
    """Convierte promedio a estado"""
    return "Aprobado" if promedio >= 70 else "Reprobado"


def mostrar_reporte_estudiante(estudiante):
    """Imprime un reporte completo y claro del estudiante"""
    
    # Calcular data una sola vez
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    
    # Imprimir de forma clara
    print("\n" + "="*60)
    print("REPORTE DEL ESTUDIANTE")
    print("="*60)
    print(f"Nombre: {estudiante['nombre']}")
    print(f"Edad: {estudiante['edad']}")
    print(f"Matrícula: {estudiante['matricula']}")
    
    print("\nDetalle de cursos:")
    for curso, notas in estudiante["cursos"].items():
        promedio_curso = calcular_promedio(notas)
        print(f"  {curso}: {promedio_curso:.2f}")
    
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado final: {estado}")
    print("="*60)


# ================================================================
# COMPARACIÓN
# ================================================================

print("""
PROBLEMAS ENCONTRADOS:

1. NOMBRES CONFUSOS:
   - calc_p ¿Qué es p?
   - gen_rep ¿Qué es rep?
   - e, n, c ¿Qué significan?
   
   SOLUCIÓN: Nombres descriptivos
   
2. CÓDIGO DUPLICADO:
   - "Nombre: " aparece 2 veces
   - Lógica de cálculo esparcida
   
   SOLUCIÓN: Extraer en funciones
   
3. FORMATO POBRE:
   - Concatenación de strings con +
   - Conversiones a str() innecesarias
   
   SOLUCIÓN: f-strings
   
4. LÓGICA POCO CLARA:
   - "OK" / "NO OK" poco descriptivo
   - Acceso incorrecto a diccionarios
   
   SOLUCIÓN: Nombres claros, estructura correcta

LECCIONES:
- El código funciona ≠ El código es BUENO
- La legibilidad es importante
- El refactoring es normal y necesario
- Code reviews ayudan a mejorar
""")
```

## ✅ Solución Esperada

El código refactorizado funciona igual, pero:
- Es más legible
- No tiene duplicación
- Los nombres son claros
- Es más fácil de mantener

## 🤔 Preguntas para la Clase
- ¿Cuál versión es más fácil de entender?
- ¿Cuál es más fácil de cambiar?
- ¿Qué nombre le hubieran puesto ustedes a `calc_p`?
- ¿Cómo hacen code review en equipos reales?
- ¿Qué otras mejoras sugerirían?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen type hints y docstrings:
```python
def calcular_promedio(notas: list[float]) -> float:
    """
    Calcula el promedio de una lista de notas.
    
    Args:
        notas: Lista de números entre 0 y 100
    
    Returns:
        float: El promedio de las notas
    """
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)
```

