# 🎯 Reto Clase B - Construyendo el Esqueleto

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: VSCode / Python Tutor

## 📋 Descripción
En Clase A, analizamos el sistema. En Clase B, construimos el **esqueleto completo** del programa.

El profesor traduce el análisis (diagramas, funciones identificadas) a código Python. PERO solo estructura, sin lógica:
1. Define la estructura de datos (diccionarios y listas)
2. Define todas las funciones (solo stubs)
3. Define main() que coordina
4. Muestra cómo el código se "puede leer" como un plan

Objetivo: Los estudiantes ven cómo el análisis se convierte en código. La transición del "pensamiento" al "código".

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Comienza con el esqueleto de Clase A
"Ayer analizamos. Hoy escribimos. Empezaremos con lo que todos acordamos."

Muestra el diagrama nuevamente.

### Paso 2: Construye la estructura de datos
"Primero, ¿cómo representamos un estudiante?"

```python
# Un estudiante es un diccionario:
estudiante_ejemplo = {
    "nombre": "Juan Perez",
    "edad": 17,
    "matricula": "E001",
    "cursos": {
        "Matemática": [85, 90, 88],
        "Español": [92, 88, 90],
        "Inglés": [80, 85, 82]
    }
}
```

### Paso 3: Escribe las funciones de entrada
```python
def obtener_estudiante():
    """Solicita datos de un nuevo estudiante"""
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    matricula = input("Matrícula: ")
    
    return {
        "nombre": nombre,
        "edad": int(edad),
        "matricula": matricula,
        "cursos": {}
    }

def obtener_notas_curso(nombre_curso):
    """Solicita las notas en un curso"""
    print(f"Ingresa las notas para {nombre_curso} (separadas por comas)")
    entrada = input("Notas: ")
    notas = [float(n) for n in entrada.split(",")]
    return notas
```

### Paso 4: Escribe las funciones de procesamiento
```python
def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

def calcular_promedio_estudiante(estudiante):
    """Calcula el promedio general de un estudiante"""
    todos_los_promedios = []
    
    for curso, notas in estudiante["cursos"].items():
        promedio_curso = calcular_promedio(notas)
        todos_los_promedios.append(promedio_curso)
    
    if len(todos_los_promedios) == 0:
        return 0
    
    return sum(todos_los_promedios) / len(todos_los_promedios)

def obtener_estado(promedio):
    """Determina si aprobó o reprobó"""
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"
```

### Paso 5: Escribe las funciones de salida
```python
def mostrar_reporte_estudiante(estudiante):
    """Imprime un reporte del estudiante"""
    print("\n" + "="*50)
    print("REPORTE DEL ESTUDIANTE")
    print("="*50)
    print(f"Nombre: {estudiante['nombre']}")
    print(f"Edad: {estudiante['edad']}")
    print(f"Matrícula: {estudiante['matricula']}")
    
    print("\nDetalles por curso:")
    for curso, notas in estudiante["cursos"].items():
        promedio = calcular_promedio(notas)
        print(f"  {curso}: {promedio:.2f}")
    
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado: {estado}")
    print("="*50)
```

### Paso 6: Escribe main()
```python
def main():
    """Función principal que coordina todo"""
    estudiantes = []
    
    while True:
        # Obtener estudiante
        estudiante = obtener_estudiante()
        
        # Obtener cursos (el usuario ingresa cursos)
        while True:
            nombre_curso = input("Nombre del curso (o 'fin'): ")
            if nombre_curso.lower() == "fin":
                break
            
            notas = obtener_notas_curso(nombre_curso)
            estudiante["cursos"][nombre_curso] = notas
        
        # Generar reporte
        mostrar_reporte_estudiante(estudiante)
        
        # Guardar
        estudiantes.append(estudiante)
        
        # ¿Otro estudiante?
        otro = input("¿Otro estudiante? (s/n): ")
        if otro.lower() != "s":
            break
    
    print(f"\nTotal de estudiantes registrados: {len(estudiantes)}")
```

### Paso 7: Reflexión
"¿Ven el patrón? Entrada → Procesamiento → Salida. Cada función tiene una responsabilidad. El main() coordina. Mañana llenaremos los detalles."

## 💻 Código Inicio (escribir en vivo)

```python
# ================================================================
# SISTEMA DE REGISTRO DE ESTUDIANTES - ESQUELETO
# ================================================================

# === ESTRUCTURA DE DATOS ===
# Un estudiante es un diccionario:
# {
#     "nombre": "Juan",
#     "edad": 17,
#     "matricula": "E001",
#     "cursos": {
#         "Matemática": [85, 90, 88],
#         "Español": [92, 88, 90]
#     }
# }

# === FUNCIONES DE ENTRADA ===

def obtener_estudiante():
    """Solicita datos básicos de un estudiante"""
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    matricula = input("Matrícula: ")
    
    return {
        "nombre": nombre,
        "edad": int(edad),
        "matricula": matricula,
        "cursos": {}
    }

def obtener_notas_curso(nombre_curso):
    """Solicita las notas en un curso"""
    print(f"Ingresa notas para {nombre_curso} (separadas por comas, ej: 85,90,88)")
    entrada = input("Notas: ")
    notas = [float(n.strip()) for n in entrada.split(",")]
    return notas


# === FUNCIONES DE PROCESAMIENTO ===

def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

def calcular_promedio_estudiante(estudiante):
    """Calcula el promedio general de un estudiante"""
    todos_los_promedios = []
    
    for curso, notas in estudiante["cursos"].items():
        promedio = calcular_promedio(notas)
        todos_los_promedios.append(promedio)
    
    if len(todos_los_promedios) == 0:
        return 0
    
    return sum(todos_los_promedios) / len(todos_los_promedios)

def obtener_estado(promedio):
    """Determina el estado del estudiante"""
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"


# === FUNCIONES DE SALIDA ===

def mostrar_reporte_estudiante(estudiante):
    """Imprime un reporte detallado del estudiante"""
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    
    print("\n" + "="*60)
    print("REPORTE DEL ESTUDIANTE")
    print("="*60)
    print(f"Nombre: {estudiante['nombre']}")
    print(f"Edad: {estudiante['edad']}")
    print(f"Matrícula: {estudiante['matricula']}")
    
    print("\nDetalles por curso:")
    for curso, notas in estudiante["cursos"].items():
        promedio_curso = calcular_promedio(notas)
        print(f"  {curso}: {promedio_curso:.2f}")
    
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado: {estado}")
    print("="*60)

def mostrar_estadisticas_generales(estudiantes):
    """Imprime estadísticas de todos los estudiantes"""
    if not estudiantes:
        return
    
    print("\n" + "="*60)
    print("ESTADÍSTICAS GENERALES")
    print("="*60)
    print(f"Total de estudiantes: {len(estudiantes)}")
    
    promedios = [calcular_promedio_estudiante(e) for e in estudiantes]
    promedio_general = sum(promedios) / len(promedios) if promedios else 0
    
    aprobados = sum(1 for p in promedios if p >= 70)
    reprobados = len(estudiantes) - aprobados
    
    print(f"Promedio de la clase: {promedio_general:.2f}")
    print(f"Aprobados: {aprobados}")
    print(f"Reprobados: {reprobados}")
    print("="*60)


# === FUNCIÓN PRINCIPAL ===

def main():
    """Función principal que coordina todo el sistema"""
    print("="*60)
    print("SISTEMA DE REGISTRO DE ESTUDIANTES - DA VINCI UNIVERSITY")
    print("="*60)
    
    estudiantes = []
    
    while True:
        print("\n1. Registrar estudiante")
        print("2. Ver estudiantes")
        print("3. Salir")
        opcion = input("Opción: ")
        
        if opcion == "1":
            # Registrar estudiante
            estudiante = obtener_estudiante()
            
            # Agregar cursos
            while True:
                nombre_curso = input("Nombre del curso (o 'fin' para terminar): ")
                if nombre_curso.lower() == "fin":
                    break
                
                notas = obtener_notas_curso(nombre_curso)
                estudiante["cursos"][nombre_curso] = notas
            
            # Mostrar reporte
            mostrar_reporte_estudiante(estudiante)
            
            # Guardar
            estudiantes.append(estudiante)
            
        elif opcion == "2":
            # Ver estadísticas
            mostrar_estadisticas_generales(estudiantes)
            
        elif opcion == "3":
            print("¡Adiós!")
            break


# === PUNTO DE ENTRADA ===

if __name__ == "__main__":
    main()
```

## ✅ Solución Esperada

Cuando se ejecuta y el usuario registra un estudiante con 2 cursos:
```
============================================================
SISTEMA DE REGISTRO DE ESTUDIANTES - DA VINCI UNIVERSITY
============================================================

1. Registrar estudiante
2. Ver estudiantes
3. Salir
Opción: 1
Nombre: Juan Perez
Edad: 17
Matrícula: E001
Nombre del curso: Matemática
Ingresa notas para Matemática (separadas por comas, ej: 85,90,88)
Notas: 85,90,88
Nombre del curso: Español
Ingresa notas para Español (separadas por comas, ej: 85,90,88)
Notas: 92,88,90
Nombre del curso: fin

============================================================
REPORTE DEL ESTUDIANTE
============================================================
Nombre: Juan Perez
Edad: 17
Matrícula: E001

Detalles por curso:
  Matemática: 87.67
  Español: 90.00

Promedio general: 88.83
Estado: Aprobado
============================================================
```

## 🤔 Preguntas para la Clase
- ¿Cómo representa Python un estudiante? ¿Por qué diccionario?
- ¿Por qué las notas de un curso son una lista?
- ¿Cuántos niveles de anidación (nesting) ves en la estructura?
- ¿Cómo se conectan las funciones? ¿Cuál llama a cuál?
- ¿Qué hubiera pasado si NO hubiéramos analizado antes?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen persistencia (guardar en archivo):
```python
def guardar_estudiantes(estudiantes, archivo="estudiantes.txt"):
    """Guarda los estudiantes en un archivo"""
    with open(archivo, "w") as f:
        for e in estudiantes:
            f.write(f"{e['nombre']},{e['edad']},{e['matricula']}\n")

# Llámalo desde main() antes de salir:
# if opcion == "3":
#     guardar_estudiantes(estudiantes)
#     print("¡Adiós!")
#     break
```

