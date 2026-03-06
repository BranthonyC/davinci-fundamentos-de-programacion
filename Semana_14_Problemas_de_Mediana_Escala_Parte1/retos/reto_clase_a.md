# 🎯 Reto Clase A - Análisis del Sistema

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: Excalidraw / Pizarra Digital

## 📋 Descripción
Este reto introduce un **proyecto de mediana escala real**: Sistema de Registro de Estudiantes para la Universidad Da Vinci.

El profesor NO presenta una solución lista. En su lugar, facilita un **análisis colaborativo** en vivo:
1. Se describe el problema verbalmente
2. Los estudiantes identifican "¿qué necesitamos?"
3. Se dibuja un diagrama del sistema
4. Se identifican datos de entrada, procesamiento, salida

Al final, los estudiantes tienen un **mapa mental** del proyecto antes de escribir una línea de código.

## 🎬 Guión para el Profesor (Live Coding / Pizarra)

### Paso 1: Plantea el problema
"Imaginen que trabajamos para la Universidad Da Vinci. Necesitan un software que:
- Registre estudiantes (nombre, edad, matrícula)
- Registre sus notas en diferentes cursos
- Calcule promedios
- Genere reportes
- Muestre si están aprobados o no

¿Qué necesitamos para hacer esto?"

### Paso 2: Brainstorm con la clase
Anota en la pizarra (o Excalidraw) las respuestas:
- "Necesitamos guardar datos de estudiantes"
- "Necesitamos guardar notas"
- "Necesitamos calcular promedio"
- "Necesitamos imprimir reportes"

### Paso 3: Organiza en categorías
```
ENTRADA (Input):
- Nombre del estudiante
- Edad del estudiante
- Matrícula
- Notas en cursos

PROCESAMIENTO (Logic):
- Validar datos
- Calcular promedios
- Determinar estado

SALIDA (Output):
- Reporte de estudiante
- Lista de estudiantes
- Estadísticas generales
```

### Paso 4: Dibuja el flujo general
En Excalidraw:
```
                        SISTEMA
                       /  |   \
                      /   |    \
          Entrada ← Proceso → Salida
            |         |        |
         Datos      Cálculos  Reportes
        Cursos      Validación Estadísticas
```

### Paso 5: Identifica funciones necesarias
"¿Qué funciones nos hacen falta? Pensemos en lo que hace el software."

Lista conjunta:
- obtener_estudiante()
- obtener_notas()
- calcular_promedio()
- generar_reporte()
- mostrar_estadisticas_generales()

### Paso 6: Diagrama de datos
"¿Cómo representamos un estudiante?"

```
Estudiante:
├── nombre: "Juan"
├── edad: 17
├── matricula: "E001"
└── cursos: {
    ├── "Matemática": [85, 90, 88],
    ├── "Español": [92, 88, 90],
    └── "Inglés": [80, 85, 82]
}
```

### Paso 7: Reflexión
"¿Ven? Antes de escribir código, PENSAMOS. Sabemos qué datos necesitamos, qué funciones, cómo se conectan. Esto es **análisis de requisitos**."

## 💻 Código Inicio (solo estructura, sin detalles)

```python
# ESTRUCTURA DEL SISTEMA (sin implementación)

# === DATOS ===
# Estructura de un estudiante:
# {
#     "nombre": "Juan",
#     "edad": 17,
#     "matricula": "E001",
#     "cursos": {
#         "Matemática": [85, 90, 88],
#         "Español": [92, 88, 90]
#     }
# }

# === FUNCIONES ===

def obtener_estudiante():
    """Solicita datos de un nuevo estudiante"""
    pass

def obtener_notas_curso(nombre_curso):
    """Solicita las notas de un estudiante en un curso"""
    pass

def calcular_promedio_estudiante(estudiante):
    """Calcula el promedio general de un estudiante"""
    pass

def calcular_promedio_curso(notas):
    """Calcula el promedio de un conjunto de notas"""
    pass

def generar_reporte_estudiante(estudiante):
    """Imprime un reporte completo del estudiante"""
    pass

def mostrar_estadisticas_generales(estudiantes):
    """Imprime estadísticas de todos los estudiantes"""
    pass

def main():
    """Función principal"""
    pass

if __name__ == "__main__":
    main()
```

## ✅ Solución Esperada

El resultado de Clase A es el **análisis y diagrama**. El código es solo un esqueleto vacío. Será implementado en Clase B.

## 🤔 Preguntas para la Clase
- ¿Qué datos necesitamos almacenar de un estudiante?
- ¿Cuántos niveles de información hay? (estudiante → cursos → notas)
- ¿Qué funciones creen que serán las más difíciles de implementar?
- ¿Cómo representarían los datos en Python? (listas, diccionarios, etc.)
- ¿Qué pasa si un estudiante no tiene notas en algún curso?

## 🔥 Variación Avanzada (si hay tiempo)

Aggrega más complejidad:
- Carreras (Ingeniería, Biología, etc.)
- Semestres
- Profesores
- Aulas

¿Cómo cambia el diagrama? ¿Las funciones?

