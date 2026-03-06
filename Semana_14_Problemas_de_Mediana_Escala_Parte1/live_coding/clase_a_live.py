# ================================================================
# SEMANA 14 - CLASE A: ANÁLISIS DEL SISTEMA
# ================================================================
# Tema: Descomponer un problema mediano en componentes
# Duración: 50 minutos (live + pizarra)
# Herramienta recomendada: Excalidraw o pizarra física
# 
# Objetivo: Ver cómo ANALIZAR un problema real antes de codificar
# ================================================================

# PROBLEMA:
# Crear un Sistema de Registro de Estudiantes para la Universidad Da Vinci
# Debe permitir:
# - Registrar estudiantes (nombre, edad, matrícula)
# - Agregar notas en distintos cursos
# - Calcular promedios
# - Mostrar reportes
# - Ver estadísticas generales

# ================================================================
# ANÁLISIS EN VIVO (esto se hace en la pizarra, no es código Python)
# ================================================================

# PASO 1: IDENTIFICAR ENTIDADES
# ¿Qué cosas principales maneja el sistema?
# - Estudiantes
# - Cursos
# - Notas
# - Reportes

# PASO 2: ATRIBUTOS DE CADA ENTIDAD
# Estudiante:
#   - nombre (string)
#   - edad (número)
#   - matrícula (string)
#   - cursos (diccionario)
# 
# Curso:
#   - nombre (string)
#   - notas (lista de números)

# PASO 3: OPERACIONES NECESARIAS
# ENTRADA:
#   - obtener_estudiante()
#   - obtener_notas_curso()
#
# PROCESAMIENTO:
#   - calcular_promedio()
#   - calcular_promedio_estudiante()
#   - determinar_estado()
#
# SALIDA:
#   - mostrar_reporte_estudiante()
#   - mostrar_estadisticas_generales()

# PASO 4: FLUJO GENERAL
# 1. Usuario elige opción (registrar / ver / salir)
# 2. Si registra: obtiene datos → agrega cursos → muestra reporte → guarda
# 3. Si ve: muestra estadísticas de todos
# 4. Si salir: termina

# PASO 5: ESTRUCTURA DE DATOS
# estudiante = {
#     "nombre": "Juan",
#     "edad": 17,
#     "matricula": "E001",
#     "cursos": {
#         "Matemática": [85, 90, 88],
#         "Español": [92, 88, 90]
#     }
# }
# 
# estudiantes = [estudiante1, estudiante2, ...]

# ================================================================
# TRADUCCIÓN A CÓDIGO: ESQUELETO (Sin implementación)
# ================================================================

print("ANÁLISIS DEL SISTEMA DE REGISTRO")
print("="*60)
print("""
ENTIDADES:
- Estudiante (nombre, edad, matrícula, cursos)
- Cursos (diccionario de nombre → lista de notas)

OPERACIONES:
1. Obtener datos del estudiante
2. Obtener notas de un curso
3. Calcular promedio (de una lista)
4. Calcular promedio general (de un estudiante)
5. Determinar estado (aprobado/reprobado)
6. Mostrar reporte individual
7. Mostrar estadísticas generales
8. Menú principal (orquestar todo)

ESTRUCTURA DE DATOS:
estudiante = {
    "nombre": string,
    "edad": int,
    "matricula": string,
    "cursos": {
        "nombre_curso": [nota1, nota2, nota3],
        ...
    }
}

FLUJO PRINCIPAL:
main()
├── Mostrar menú
├── Opción 1: Registrar
│   ├── obtener_estudiante()
│   ├── Bucle: obtener_notas_curso()
│   ├── calcular_promedio_estudiante()
│   ├── mostrar_reporte_estudiante()
│   └── Guardar en lista
├── Opción 2: Ver estadísticas
│   └── mostrar_estadisticas_generales()
└── Opción 3: Salir
""")
print("="*60)

# Esqueleto de funciones (solo nombres y docstrings, sin código)

def obtener_estudiante():
    """
    Solicita al usuario los datos básicos de un estudiante
    
    Retorna: diccionario con nombre, edad, matrícula y cursos vacío
    """
    pass


def obtener_notas_curso(nombre_curso):
    """
    Solicita al usuario las notas en un curso específico
    
    Parámetro: nombre_curso (string)
    Retorna: lista de números (notas)
    """
    pass


def calcular_promedio(notas):
    """
    Calcula el promedio de una lista de notas
    
    Parámetro: notas (lista de números)
    Retorna: número (el promedio)
    """
    pass


def calcular_promedio_estudiante(estudiante):
    """
    Calcula el promedio general de un estudiante
    (promedio de todos sus cursos)
    
    Parámetro: estudiante (diccionario)
    Retorna: número (promedio general)
    """
    pass


def obtener_estado(promedio):
    """
    Determina si un estudiante aprobó o reprobó
    
    Parámetro: promedio (número)
    Retorna: string ("Aprobado" o "Reprobado")
    """
    pass


def mostrar_reporte_estudiante(estudiante):
    """
    Imprime un reporte detallado de un estudiante
    incluyendo notas, promedio y estado
    
    Parámetro: estudiante (diccionario)
    Retorna: nada (solo imprime)
    """
    pass


def mostrar_estadisticas_generales(estudiantes):
    """
    Imprime estadísticas generales de todos los estudiantes
    
    Parámetro: estudiantes (lista de diccionarios)
    Retorna: nada (solo imprime)
    """
    pass


def main():
    """
    Función principal que coordina todo el sistema
    Muestra menú y responde a las opciones del usuario
    """
    pass


# ================================================================
# RESUMEN DEL ANÁLISIS
# ================================================================

print("\nRESUMEN:")
print("""
La clase pasada ANALIZAMOS el sistema.

Identificamos:
1. Las ENTIDADES (estudiante, curso, nota)
2. Sus ATRIBUTOS (nombre, edad, matrícula, etc.)
3. Las OPERACIONES necesarias (7 funciones)
4. La ESTRUCTURA DE DATOS (diccionarios y listas)
5. El FLUJO GENERAL (menú → opción → acción)

Ahora, cuando codifiquemos, sabemos EXACTAMENTE qué hacer.

Mañana en Clase B: Implementaremos cada función.
""")

