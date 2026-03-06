# 🎯 Reto Clase A - Implementación Función por Función

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: Python Tutor / VSCode

## 📋 Descripción
En Semana 14, construimos el esqueleto del Sistema de Registro. En Semana 15, lo implementamos completamente.

Este reto enseña **desarrollo incremental**: implementar UNA función, PROBARLA, luego implementar la siguiente. No esperar a terminar todo antes de probar.

El profesor:
1. Toma una función del esqueleto
2. La implementa completamente
3. La prueba con datos de ejemplo
4. Muestra el output
5. Pasa a la siguiente función

Al final, el sistema completo funciona. Los estudiantes ven que el desarrollo incremental reduce errores.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Recuerda el esqueleto de Semana 14
"Semana pasada diseñamos esto. Hoy lo completamos. Veremos cómo las funciones pequeñas se prueban independientemente."

### Paso 2: Implementa y prueba la función 1
```python
def calcular_promedio(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

# Prueba inmediata
print(calcular_promedio([85, 90, 88]))  # Esperado: 87.67
print(calcular_promedio([]))            # Esperado: 0
```

### Paso 3: Implementa y prueba la función 2
```python
def obtener_estado(promedio):
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"

# Prueba inmediata
print(obtener_estado(85))  # Esperado: Aprobado
print(obtener_estado(60))  # Esperado: Reprobado
```

### Paso 4: Implementa y prueba funciones de entrada
```python
# (Mostrar cómo se recolectan datos)
```

### Paso 5: Integra todo en main()
"Ahora que cada función funciona, las conectamos."

### Paso 6: Prueba el sistema completo
Simula un usuario registrando un estudiante.

### Paso 7: Reflexión
"¿Qué aprendimos? Si probamos cada función mientras la escribimos, los bugs son más fáciles de encontrar. Si esperas a terminar todo, no sabes dónde están los problemas."

## 💻 Código Inicio (escribir en vivo)

```python
# IMPLEMENTACIÓN FUNCIÓN POR FUNCIÓN

# === FUNCIÓN 1: VALIDADORES ===

def es_nota_valida(nota):
    """Valida que la nota esté entre 0 y 100"""
    try:
        n = float(nota)
        return 0 <= n <= 100
    except:
        return False


# === FUNCIÓN 2: CALCULADORES ===

def calcular_promedio(notas):
    """Calcula promedio de lista de notas"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def calcular_promedio_estudiante(estudiante):
    """Calcula promedio general de estudiante"""
    promedios = []
    for notas in estudiante["cursos"].values():
        promedios.append(calcular_promedio(notas))
    
    if not promedios:
        return 0
    return sum(promedios) / len(promedios)


# === FUNCIÓN 3: EVALUADORES ===

def obtener_estado(promedio):
    """Determina Aprobado/Reprobado"""
    return "Aprobado" if promedio >= 70 else "Reprobado"


# === FUNCIÓN 4: ENTRADA ===

def obtener_estudiante():
    """Recolecta datos del estudiante"""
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
    """Recolecta notas de un curso"""
    print(f"Ingresa notas para {nombre_curso} (separadas por comas)")
    entrada = input("Notas: ")
    
    notas = []
    for nota_str in entrada.split(","):
        nota = float(nota_str.strip())
        if es_nota_valida(nota):
            notas.append(nota)
        else:
            print(f"Nota {nota} está fuera de rango")
    
    return notas


# === FUNCIÓN 5: SALIDA ===

def mostrar_reporte_estudiante(estudiante):
    """Imprime reporte del estudiante"""
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    
    print("\n" + "="*60)
    print("REPORTE DEL ESTUDIANTE")
    print("="*60)
    print(f"Nombre: {estudiante['nombre']}")
    print(f"Edad: {estudiante['edad']}")
    print(f"Matrícula: {estudiante['matricula']}")
    
    print("\nNotas por curso:")
    for curso, notas in estudiante["cursos"].items():
        prom = calcular_promedio(notas)
        print(f"  {curso}: {prom:.2f}")
    
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado: {estado}")
    print("="*60)


def mostrar_estadisticas_generales(estudiantes):
    """Imprime estadísticas de todos"""
    if not estudiantes:
        print("No hay estudiantes registrados")
        return
    
    print("\n" + "="*60)
    print("ESTADÍSTICAS GENERALES")
    print("="*60)
    
    promedios = [calcular_promedio_estudiante(e) for e in estudiantes]
    promedio_clase = sum(promedios) / len(promedios)
    aprobados = sum(1 for p in promedios if p >= 70)
    reprobados = len(estudiantes) - aprobados
    
    print(f"Total: {len(estudiantes)}")
    print(f"Promedio de clase: {promedio_clase:.2f}")
    print(f"Aprobados: {aprobados}")
    print(f"Reprobados: {reprobados}")
    print("="*60)


# === MAIN ===

def main():
    """Coordina el sistema"""
    print("="*60)
    print("SISTEMA DE REGISTRO - DA VINCI UNIVERSITY")
    print("="*60)
    
    estudiantes = []
    
    while True:
        print("\n1. Registrar estudiante")
        print("2. Ver estadísticas")
        print("3. Salir")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            estudiante = obtener_estudiante()
            
            while True:
                curso = input("Curso (o 'fin'): ")
                if curso.lower() == "fin":
                    break
                notas = obtener_notas_curso(curso)
                estudiante["cursos"][curso] = notas
            
            mostrar_reporte_estudiante(estudiante)
            estudiantes.append(estudiante)
            
        elif opcion == "2":
            mostrar_estadisticas_generales(estudiantes)
            
        elif opcion == "3":
            print("¡Adiós!")
            break


if __name__ == "__main__":
    main()
```

## ✅ Solución Esperada

Cuando se ejecuta correctamente con un estudiante:
```
============================================================
SISTEMA DE REGISTRO - DA VINCI UNIVERSITY
============================================================

1. Registrar estudiante
2. Ver estadísticas
3. Salir
Opción: 1
Nombre: Juan Perez
Edad: 17
Matrícula: E001
Curso (o 'fin'): Matemática
Ingresa notas para Matemática (separadas por comas)
Notas: 85,90,88
Curso (o 'fin'): Español
Ingresa notas para Español (separadas por comas)
Notas: 92,88,90
Curso (o 'fin'): fin

============================================================
REPORTE DEL ESTUDIANTE
============================================================
Nombre: Juan Perez
Edad: 17
Matrícula: E001

Notas por curso:
  Matemática: 87.67
  Español: 90.00

Promedio general: 88.83
Estado: Aprobado
============================================================
```

## 🤔 Preguntas para la Clase
- ¿Por qué probamos cada función independientemente?
- ¿Qué pasaría si encontramos un bug en calcular_promedio()?
- ¿Cómo sabemos que obtener_estudiante() funciona bien?
- ¿Cuál es la ventaja de probar incremental?
- Si queremos cambiar "Aprobado" a "APROBADO", ¿dónde lo hacemos?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen validación más estricta:
```python
def validar_nombre(nombre):
    return len(nombre.strip()) > 0

def validar_edad(edad):
    try:
        e = int(edad)
        return 0 <= e <= 120
    except:
        return False

# Luego úsenlas en obtener_estudiante():
def obtener_estudiante():
    while True:
        nombre = input("Nombre: ")
        if validar_nombre(nombre):
            break
        print("Nombre inválido")
    
    while True:
        edad = input("Edad: ")
        if validar_edad(edad):
            break
        print("Edad inválida")
    
    # ... etc
```

