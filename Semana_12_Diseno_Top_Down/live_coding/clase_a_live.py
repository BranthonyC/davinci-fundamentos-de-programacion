# ================================================================
# SEMANA 12 - CLASE A: DISEÑO TOP-DOWN (Esqueleto)
# ================================================================
# Tema: Descomponer un problema grande en funciones
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o dibujador (Excalidraw)
# 
# Objetivo: Ver cómo el diseño top-down nos da una ESTRUCTURA clara
# antes de escribir ni una línea de lógica.
# ================================================================

# === PASO 1: DEFINIR EL PROBLEMA (SIN CÓDIGO AÚN) ===
# En la clase, antes de escribir código, discutimos:
# "Queremos un programa que genere reportes de estudiantes"
# Preguntas: ¿Qué datos necesitamos? ¿Qué procesamos? ¿Qué mostramos?
#
# RESPUESTA (del brainstorm con la clase):
# 1. Obtener datos del estudiante (nombre, notas)
# 2. Calcular el promedio
# 3. Determinar si aprobó o reprobó
# 4. Mostrar un reporte bonito

# === PASO 2: DIBUJAR LA JERARQUÍA ===
# En Excalidraw o la pizarra (no en código):
#
#                    main()
#                    /  |  \  \
#                   /   |   \  \
#         obtener_  calcular_ determinar_ mostrar_
#         estudiante promedio  estado     reporte


# === PASO 3: ESCRIBIR EL ESQUELETO EN PYTHON ===
# Solo NOMBRES DE FUNCIONES y DOCSTRINGS
# Nada de implementación. Solo "pass" (que significa "hacer nada")

def obtener_estudiantes():
    """Solicita al usuario el nombre y las notas de un estudiante.
    
    Retorna: diccionario con 'nombre' y 'notas', o None si el usuario termina
    """
    pass


def calcular_promedio(notas):
    """Calcula el promedio aritmético de una lista de notas.
    
    Parámetro: notas (lista de números)
    Retorna: número (el promedio)
    """
    pass


def determinar_estado(promedio):
    """Determina si un estudiante aprobó o reprobó.
    
    Parámetro: promedio (número)
    Retorna: cadena ("Aprobado" o "Reprobado")
    """
    pass


def mostrar_reporte(nombre, promedio, estado):
    """Imprime un reporte formateado en la pantalla.
    
    Parámetros:
    - nombre: cadena con el nombre del estudiante
    - promedio: número con el promedio
    - estado: cadena con "Aprobado" o "Reprobado"
    
    Retorna: nada (solo imprime)
    """
    pass


def main():
    """Función principal que coordina todo el flujo del programa.
    
    Flujo:
    1. Obtiene datos del estudiante
    2. Calcula el promedio
    3. Determina el estado
    4. Muestra el reporte
    5. Repite hasta que el usuario termine
    """
    estudiantes = []
    
    # Bucle principal
    while True:
        # Paso 1: Obtener datos
        estudiante = obtener_estudiantes()
        
        # Si retorna None, el usuario quiere terminar
        if estudiante is None:
            break
        
        # Paso 2: Procesar datos
        promedio = calcular_promedio(estudiante["notas"])
        
        # Paso 3: Evaluar
        estado = determinar_estado(promedio)
        
        # Paso 4: Mostrar
        mostrar_reporte(estudiante["nombre"], promedio, estado)
        
        # Guardar para estadísticas
        estudiantes.append(estudiante)
    
    # Resumen final
    print(f"\n=== RESUMEN ===")
    print(f"Total de estudiantes procesados: {len(estudiantes)}")


# === PUNTO DE ENTRADA ===
if __name__ == "__main__":
    main()


# ================================================================
# NOTAS PEDAGÓGICAS
# ================================================================
# 1. Este código NO FUNCIONA (todavía). Todas las funciones son "pass"
# 2. Pero la ESTRUCTURA es clara. Se lee como un plan.
# 3. Mañana (Clase B) implementaremos cada función
# 4. El que diseña top-down sabe qué va a hacer ANTES de escribirlo
# 5. Si algo falta, es fácil agregar una nueva función
# 6. Si algo está mal, el impacto es localizado (una función)

