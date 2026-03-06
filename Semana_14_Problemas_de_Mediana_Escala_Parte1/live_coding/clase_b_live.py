# ================================================================
# SEMANA 14 - CLASE B: CONSTRUYENDO EL ESQUELETO
# ================================================================
# Tema: Traducir análisis a código (implementación de esqueleto)
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Python Tutor
# 
# Objetivo: Ver cómo el análisis se convierte en código completo
# (sin lógica detallada, solo estructura)
# ================================================================

# ================================================================
# SISTEMA DE REGISTRO DE ESTUDIANTES - ESQUELETO COMPLETO
# ================================================================

# === FUNCIONES DE ENTRADA ===

def obtener_estudiante():
    """
    Solicita al usuario los datos básicos de un estudiante
    
    Retorna: diccionario con nombre, edad, matrícula y cursos vacío
    """
    print("\n" + "-"*50)
    nombre = input("Nombre del estudiante: ")
    edad = input("Edad: ")
    matricula = input("Matrícula: ")
    
    return {
        "nombre": nombre,
        "edad": int(edad),
        "matricula": matricula,
        "cursos": {}
    }


def obtener_notas_curso(nombre_curso):
    """
    Solicita al usuario las notas en un curso específico
    
    Parámetro: nombre_curso (string)
    Retorna: lista de números (notas)
    """
    print(f"\nIngresa las notas para {nombre_curso}")
    print("(Separadas por comas, ej: 85,90,88)")
    
    entrada = input("Notas: ")
    
    # Convertir string "85,90,88" a lista [85.0, 90.0, 88.0]
    notas = [float(n.strip()) for n in entrada.split(",")]
    
    return notas


# === FUNCIONES DE PROCESAMIENTO ===

def calcular_promedio(notas):
    """
    Calcula el promedio de una lista de notas
    
    Parámetro: notas (lista de números)
    Retorna: número (el promedio)
    """
    if len(notas) == 0:
        return 0
    
    suma = sum(notas)
    cantidad = len(notas)
    promedio = suma / cantidad
    
    return promedio


def calcular_promedio_estudiante(estudiante):
    """
    Calcula el promedio general de un estudiante
    (promedio de todos sus cursos)
    
    Parámetro: estudiante (diccionario)
    Retorna: número (promedio general)
    """
    # Obtener los promedios de cada curso
    promedios_cursos = []
    
    for nombre_curso, notas in estudiante["cursos"].items():
        promedio_curso = calcular_promedio(notas)
        promedios_cursos.append(promedio_curso)
    
    # Calcular el promedio de los promedios
    if len(promedios_cursos) == 0:
        return 0
    
    promedio_general = sum(promedios_cursos) / len(promedios_cursos)
    
    return promedio_general


def obtener_estado(promedio):
    """
    Determina si un estudiante aprobó o reprobó
    
    Parámetro: promedio (número)
    Retorna: string ("Aprobado" o "Reprobado")
    """
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"


# === FUNCIONES DE SALIDA ===

def mostrar_reporte_estudiante(estudiante):
    """
    Imprime un reporte detallado de un estudiante
    incluyendo notas, promedio y estado
    
    Parámetro: estudiante (diccionario)
    Retorna: nada (solo imprime)
    """
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    
    print("\n" + "="*60)
    print("REPORTE DEL ESTUDIANTE")
    print("="*60)
    print(f"Nombre: {estudiante['nombre']}")
    print(f"Edad: {estudiante['edad']}")
    print(f"Matrícula: {estudiante['matricula']}")
    
    print("\nNotas por curso:")
    for nombre_curso, notas in estudiante["cursos"].items():
        promedio_curso = calcular_promedio(notas)
        print(f"  {nombre_curso}: {promedio_curso:.2f}")
    
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado: {estado}")
    print("="*60)


def mostrar_estadisticas_generales(estudiantes):
    """
    Imprime estadísticas generales de todos los estudiantes
    
    Parámetro: estudiantes (lista de diccionarios)
    Retorna: nada (solo imprime)
    """
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados aún")
        return
    
    print("\n" + "="*60)
    print("ESTADÍSTICAS GENERALES")
    print("="*60)
    
    # Calcular datos
    total = len(estudiantes)
    promedios = [calcular_promedio_estudiante(e) for e in estudiantes]
    promedio_clase = sum(promedios) / len(promedios)
    aprobados = sum(1 for p in promedios if p >= 70)
    reprobados = total - aprobados
    
    print(f"Total de estudiantes: {total}")
    print(f"Promedio de la clase: {promedio_clase:.2f}")
    print(f"Aprobados: {aprobados}")
    print(f"Reprobados: {reprobados}")
    print("="*60)


# === FUNCIÓN PRINCIPAL ===

def main():
    """
    Función principal que coordina todo el sistema
    Muestra menú y responde a las opciones del usuario
    """
    print("\n" + "="*60)
    print("SISTEMA DE REGISTRO DE ESTUDIANTES - DA VINCI UNIVERSITY")
    print("="*60)
    
    estudiantes = []
    
    while True:
        print("\n" + "-"*60)
        print("MENÚ PRINCIPAL")
        print("-"*60)
        print("1. Registrar nuevo estudiante")
        print("2. Ver estadísticas generales")
        print("3. Salir")
        print("-"*60)
        
        opcion = input("Elige una opción (1-3): ")
        
        if opcion == "1":
            # === REGISTRAR ESTUDIANTE ===
            print("\n*** REGISTRO DE NUEVO ESTUDIANTE ***")
            
            # Obtener datos básicos
            estudiante = obtener_estudiante()
            
            # Obtener notas de cursos
            print("\nAhora agrega los cursos del estudiante")
            while True:
                nombre_curso = input("Nombre del curso (o 'fin' para terminar): ")
                
                if nombre_curso.lower() == "fin":
                    break
                
                notas = obtener_notas_curso(nombre_curso)
                estudiante["cursos"][nombre_curso] = notas
            
            # Mostrar reporte
            mostrar_reporte_estudiante(estudiante)
            
            # Guardar en lista
            estudiantes.append(estudiante)
            print("\n✓ Estudiante registrado exitosamente")
            
        elif opcion == "2":
            # === VER ESTADÍSTICAS ===
            print("\n*** ESTADÍSTICAS GENERALES ***")
            mostrar_estadisticas_generales(estudiantes)
            
        elif opcion == "3":
            # === SALIR ===
            print("\n¡Gracias por usar el sistema!")
            print(f"Total de estudiantes registrados en esta sesión: {len(estudiantes)}")
            break
            
        else:
            print("✗ Opción no válida. Intenta de nuevo.")


# === PUNTO DE ENTRADA ===

if __name__ == "__main__":
    main()

# ================================================================
# NOTAS PEDAGÓGICAS
# ================================================================
# Este es el esqueleto COMPLETO con TODA la estructura implementada.
# Las funciones tienen la lógica básica.
# Cada función hace su trabajo sin depender de detalles de otras.
# El main() orquesta todo.

