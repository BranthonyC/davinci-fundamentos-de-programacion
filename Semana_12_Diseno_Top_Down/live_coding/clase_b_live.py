# ================================================================
# SEMANA 12 - CLASE B: REFINAMIENTO EN VIVO (Implementación)
# ================================================================
# Tema: Llenar los stubs del esqueleto de Clase A
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Python Tutor
# 
# Objetivo: Mostrar que una vez que tenemos el esqueleto,
# la implementación es FÁCIL porque cada función es pequeña y clara.
# ================================================================

# === IMPLEMENTACIÓN FUNCIÓN 1: OBTENER ESTUDIANTES ===
# Responsabilidad: Recolectar datos válidos del usuario

def obtener_estudiantes():
    """Solicita al usuario el nombre y las notas de un estudiante.
    
    Retorna: diccionario con 'nombre' y 'notas', o None si el usuario termina
    """
    print("\n" + "-"*40)
    nombre = input("Nombre del estudiante (o 'fin'): ").strip()
    
    # Si escribe "fin", terminamos
    if nombre.lower() == "fin":
        return None
    
    # Si no ingresa nombre, pedimos de nuevo
    if not nombre:
        print("Error: El nombre no puede estar vacío")
        return None
    
    # Recolectar 3 notas
    print(f"Ingresa las notas de {nombre}:")
    notas = []
    
    for i in range(1, 4):
        while True:
            try:
                nota = float(input(f"  Nota {i}: "))
                
                # Validar rango
                if 0 <= nota <= 100:
                    notas.append(nota)
                    break
                else:
                    print("  Error: La nota debe estar entre 0 y 100")
            
            except ValueError:
                print("  Error: Debes ingresar un número válido")
    
    # Retornar diccionario con los datos
    return {
        "nombre": nombre,
        "notas": notas
    }


# === IMPLEMENTACIÓN FUNCIÓN 2: CALCULAR PROMEDIO ===
# Responsabilidad: Transformar lista de notas en un número

def calcular_promedio(notas):
    """Calcula el promedio aritmético de una lista de notas.
    
    Parámetro: notas (lista de números)
    Retorna: número (el promedio)
    """
    if len(notas) == 0:
        return 0
    
    suma_total = sum(notas)
    cantidad = len(notas)
    promedio = suma_total / cantidad
    
    return promedio


# === IMPLEMENTACIÓN FUNCIÓN 3: DETERMINAR ESTADO ===
# Responsabilidad: Evaluar si aprobó o reprobó

def determinar_estado(promedio):
    """Determina si un estudiante aprobó o reprobó.
    
    Parámetro: promedio (número)
    Retorna: cadena ("Aprobado" o "Reprobado")
    """
    if promedio >= 70:
        return "Aprobado"
    else:
        return "Reprobado"


# === IMPLEMENTACIÓN FUNCIÓN 4: MOSTRAR REPORTE ===
# Responsabilidad: Presentar la información de forma bonita

def mostrar_reporte(nombre, promedio, estado):
    """Imprime un reporte formateado en la pantalla.
    
    Parámetros:
    - nombre: cadena con el nombre del estudiante
    - promedio: número con el promedio
    - estado: cadena con "Aprobado" o "Reprobado"
    
    Retorna: nada (solo imprime)
    """
    print("\n" + "="*50)
    print("REPORTE DEL ESTUDIANTE")
    print("="*50)
    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}/100")
    print(f"Estado: {estado}")
    
    # Mensaje personalizado
    if estado == "Aprobado":
        print("¡Felicidades por tu desempeño!")
    else:
        print("Recuerda que puedes mejorar en el próximo período")
    
    print("="*50)


# === IMPLEMENTACIÓN FUNCIÓN MAIN ===
# Responsabilidad: Coordinar todo el flujo

def main():
    """Función principal que coordina todo el flujo del programa.
    
    Flujo:
    1. Obtiene datos del estudiante
    2. Calcula el promedio
    3. Determina el estado
    4. Muestra el reporte
    5. Repite hasta que el usuario termine
    """
    print("\n" + "="*50)
    print("SISTEMA DE REPORTES DE ESTUDIANTES")
    print("="*50)
    
    estudiantes = []
    
    # Bucle principal: procesar múltiples estudiantes
    while True:
        # PASO 1: Obtener datos
        estudiante = obtener_estudiantes()
        
        # Si retorna None, el usuario escribió "fin"
        if estudiante is None:
            break
        
        # PASO 2: Calcular promedio
        promedio = calcular_promedio(estudiante["notas"])
        
        # PASO 3: Determinar estado
        estado = determinar_estado(promedio)
        
        # PASO 4: Mostrar reporte
        mostrar_reporte(estudiante["nombre"], promedio, estado)
        
        # Guardar en lista (para estadísticas)
        estudiantes.append(estudiante)
    
    # Resumen final
    print("\n" + "="*50)
    print("RESUMEN DEL SISTEMA")
    print("="*50)
    print(f"Total de estudiantes procesados: {len(estudiantes)}")
    
    if len(estudiantes) > 0:
        # Estadísticas adicionales
        promedios = [calcular_promedio(e["notas"]) for e in estudiantes]
        promedio_general = sum(promedios) / len(promedios)
        aprobados = sum(1 for p in promedios if p >= 70)
        reprobados = len(estudiantes) - aprobados
        
        print(f"Promedio general: {promedio_general:.2f}")
        print(f"Aprobados: {aprobados}")
        print(f"Reprobados: {reprobados}")
    
    print("="*50)
    print("¡Gracias por usar el sistema!")


# === PUNTO DE ENTRADA ===
if __name__ == "__main__":
    main()


# ================================================================
# FLUJO VISUAL CUANDO SE EJECUTA
# ================================================================
# 
# obtener_estudiantes()
#     ↓ (retorna {"nombre": "Juan", "notas": [85, 90, 80]})
# calcular_promedio([85, 90, 80])
#     ↓ (retorna 85.0)
# determinar_estado(85.0)
#     ↓ (retorna "Aprobado")
# mostrar_reporte("Juan", 85.0, "Aprobado")
#     ↓ (imprime reporte bonito)
# main() guarda estudiante en lista
# Repite hasta que usuario escriba "fin"
#
# ================================================================

