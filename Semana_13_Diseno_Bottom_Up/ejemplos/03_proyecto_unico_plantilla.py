"""
PLANTILLA PARA PROYECTO ÚNICO DEL CURSO
========================================
Este es un archivo plantilla que los estudiantes usan como base
para desarrollar su proyecto final del curso.

El proyecto debe ser un programa que:
1. Procese múltiples datos
2. Tenga al menos 4-5 funciones
3. Use estructuras de control (if, for, while)
4. Valide entrada del usuario
5. Muestre resultados formateados

Reemplaza TODO y las descripuciones con tu propio código.

Autor: [Tu nombre]
Fecha: [Fecha de inicio]
Descripción: [Descripción de tu proyecto]
"""

# ============================================================================
# DESCRIPCIÓN DEL PROYECTO
# ============================================================================
"""
PROYECTO: [Nombre del Proyecto]

Objetivo:
[Describe qué hace tu programa]

Funcionalidades principales:
1. [Funcionalidad 1]
2. [Funcionalidad 2]
3. [Funcionalidad 3]

Ejemplo de uso:
[Describe cómo un usuario usaría tu programa]
"""

# ============================================================================
# NIVEL 1: FUNCIONES BÁSICAS
# ============================================================================

def funcion_basica_1():
    """
    Describe qué hace esta función.
    
    Returns:
        [Tipo]: [Descripción del retorno]
    """
    pass

def funcion_basica_2():
    """
    Describe qué hace esta función.
    
    Returns:
        [Tipo]: [Descripción del retorno]
    """
    pass

def validar_entrada(entrada):
    """
    Valida entrada del usuario.
    
    Args:
        entrada: El valor a validar
    
    Returns:
        bool: True si es válido, False si no
    """
    pass

# ============================================================================
# NIVEL 2: FUNCIONES INTERMEDIAS
# ============================================================================

def procesar_datos(datos):
    """
    Procesa datos usando funciones básicas.
    
    Args:
        datos: Los datos a procesar
    
    Returns:
        [Tipo]: Resultado del procesamiento
    """
    pass

def calcular_resultados():
    """
    Realiza cálculos principales.
    
    Returns:
        dict: Diccionario con resultados
    """
    pass

# ============================================================================
# NIVEL 3: FUNCIONES DE PRESENTACIÓN
# ============================================================================

def mostrar_encabezado():
    """Muestra encabezado del programa"""
    print("=" * 70)
    print("[NOMBRE DE TU PROGRAMA]")
    print("=" * 70)

def mostrar_menu():
    """Muestra menú de opciones"""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Opción 1")
    print("2. Opción 2")
    print("3. Opción 3")
    print("4. Salir")

def mostrar_resultados(resultados):
    """
    Muestra resultados formateados.
    
    Args:
        resultados: Dict con resultados a mostrar
    """
    print("\n--- RESULTADOS ---")
    print(f"Resultado 1: {resultados.get('resultado1', 'N/A')}")
    print(f"Resultado 2: {resultados.get('resultado2', 'N/A')}")

# ============================================================================
# NIVEL 4: FUNCIÓN PRINCIPAL (ORQUESTADORA)
# ============================================================================

def main():
    """Función principal que orquesta el programa"""
    
    # Mostrar encabezado
    mostrar_encabezado()
    
    # Variable de control
    continuar = True
    
    while continuar:
        # Mostrar menú
        mostrar_menu()
        
        # Obtener opción del usuario
        opcion = input("\nIngresa opción (1-4): ").strip()
        
        # Procesar opción
        if opcion == "1":
            # TODO: Implementar opción 1
            print("\nOpción 1 seleccionada")
            # Aquí va tu código
            
        elif opcion == "2":
            # TODO: Implementar opción 2
            print("\nOpción 2 seleccionada")
            # Aquí va tu código
            
        elif opcion == "3":
            # TODO: Implementar opción 3
            print("\nOpción 3 seleccionada")
            # Aquí va tu código
            
        elif opcion == "4":
            print("\n¡Gracias por usar el programa!")
            continuar = False
            
        else:
            print("Error: Opción no válida")

# ============================================================================
# EJEMPLO DE EJECUCIÓN
# ============================================================================

def ejemplo_uso():
    """
    Función que muestra ejemplo de cómo usar el programa.
    Puedes eliminar esto cuando termines el tuyo.
    """
    print("\n" + "=" * 70)
    print("EJEMPLO DE EJECUCIÓN")
    print("=" * 70)
    
    # Ejemplo 1
    print("\nEjemplo 1:")
    # resultado = funcion_basica_1()
    # print(f"Resultado: {resultado}")
    
    # Ejemplo 2
    print("\nEjemplo 2:")
    # resultado = funcion_basica_2()
    # print(f"Resultado: {resultado}")

# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    # Descomentar para ver ejemplos
    # ejemplo_uso()
    
    # Desomentar para ejecutar programa principal
    main()

# ============================================================================
# NOTAS PARA DESARROLLAR TU PROYECTO
# ============================================================================
"""
CHECKLIST DE IMPLEMENTACIÓN:

Estructura:
  [ ] Funciones bien nombradas
  [ ] Cada función hace una cosa
  [ ] Funciones documentadas (docstrings)
  [ ] Código comentado (explicar lógica compleja)

Funcionalidad:
  [ ] Entrada válida del usuario
  [ ] Manejo de errores básicos
  [ ] Al menos 4-5 funciones
  [ ] Uso de estructuras de control (if, for, while)
  [ ] Lógica correcta para el problema

Presentación:
  [ ] Salida clara y formateada
  [ ] Menús legibles
  [ ] Mensajes de error descriptivos
  [ ] Resultados bien organizados

Pruebas:
  [ ] Probé casos normales
  [ ] Probé entrada inválida
  [ ] Probé casos límite
  [ ] Verificar cálculos

Documentación:
  [ ] README o descripción clara
  [ ] Comentarios en código complejo
  [ ] Docstrings en funciones

CONSEJOS:
- Comienza simple, luego expande
- Prueba cada función mientras programas
- No intentes hacerlo todo de una vez
- Pide ayuda si lo necesitas
- Celebra tus logros

RECURSOS:
- Repasa ejemplos de semanas anteriores
- Consulta los materiales del curso
- Experimenta y juega con el código
"""
