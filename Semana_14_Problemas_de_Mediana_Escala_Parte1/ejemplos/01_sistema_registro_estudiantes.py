"""
SISTEMA DE REGISTRO DE ESTUDIANTES
===================================
Sistema completo para gestionar estudiantes con operaciones CRUD.

Funcionalidades:
- Agregar estudiante
- Listar todos
- Buscar por ID o nombre
- Actualizar datos
- Eliminar estudiante
- Ver estadísticas

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar sistema de mediana escala
"""

# ============================================================================
# NIVEL 1: FUNCIONES DE VALIDACIÓN
# ============================================================================

def validar_nombre(nombre):
    """Valida que nombre no esté vacío y sea texto"""
    return len(nombre.strip()) > 0

def validar_edad(edad):
    """Valida que edad sea número entre 5 y 100"""
    try:
        edad_num = int(edad)
        return 5 <= edad_num <= 100
    except ValueError:
        return False

def validar_email(email):
    """Valida formato básico de email"""
    return "@" in email and "." in email

def id_existe(estudiantes, id):
    """Verifica si un ID ya existe"""
    for est in estudiantes:
        if est['id'] == id:
            return True
    return False

# ============================================================================
# NIVEL 2: FUNCIONES CRUD
# ============================================================================

def crear_estudiante(id, nombre, edad, email):
    """Crea un registro de estudiante"""
    return {
        'id': id,
        'nombre': nombre,
        'edad': int(edad),
        'email': email,
        'notas': []
    }

def agregar_estudiante(estudiantes, proximo_id):
    """Agrega nuevo estudiante al sistema"""
    
    print("\n--- AGREGAR ESTUDIANTE ---")
    
    # Validar nombre
    nombre = input("Nombre completo: ").strip()
    if not validar_nombre(nombre):
        print("Error: Nombre inválido")
        return proximo_id
    
    # Validar edad
    edad = input("Edad: ")
    if not validar_edad(edad):
        print("Error: Edad debe estar entre 5 y 100")
        return proximo_id
    
    # Validar email
    email = input("Email: ").strip()
    if not validar_email(email):
        print("Error: Email inválido (debe contener @ y .)")
        return proximo_id
    
    # Crear y agregar
    est = crear_estudiante(proximo_id, nombre, edad, email)
    estudiantes.append(est)
    
    print(f"✓ Estudiante agregado con ID {proximo_id}")
    return proximo_id + 1

def buscar_por_id(estudiantes, id):
    """Busca estudiante por ID"""
    for est in estudiantes:
        if est['id'] == id:
            return est
    return None

def buscar_por_nombre(estudiantes, nombre):
    """Busca estudiantes por nombre (búsqueda parcial)"""
    resultado = []
    nombre_lower = nombre.lower()
    
    for est in estudiantes:
        if nombre_lower in est['nombre'].lower():
            resultado.append(est)
    
    return resultado

def actualizar_estudiante(estudiantes):
    """Actualiza datos de un estudiante"""
    
    print("\n--- ACTUALIZAR ESTUDIANTE ---")
    
    try:
        id = int(input("ID a actualizar: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    est = buscar_por_id(estudiantes, id)
    if not est:
        print(f"Error: No existe estudiante con ID {id}")
        return
    
    print(f"Estudiante actual: {est['nombre']}")
    print("1. Nombre")
    print("2. Edad")
    print("3. Email")
    print("4. Agregar nota")
    
    opcion = input("¿Qué actualizar? (1-4): ")
    
    if opcion == "1":
        nuevo_nombre = input("Nuevo nombre: ").strip()
        if validar_nombre(nuevo_nombre):
            est['nombre'] = nuevo_nombre
            print("✓ Actualizado")
        else:
            print("Error: Nombre inválido")
    
    elif opcion == "2":
        nueva_edad = input("Nueva edad: ")
        if validar_edad(nueva_edad):
            est['edad'] = int(nueva_edad)
            print("✓ Actualizado")
        else:
            print("Error: Edad inválida")
    
    elif opcion == "3":
        nuevo_email = input("Nuevo email: ").strip()
        if validar_email(nuevo_email):
            est['email'] = nuevo_email
            print("✓ Actualizado")
        else:
            print("Error: Email inválido")
    
    elif opcion == "4":
        try:
            nota = float(input("Nueva nota (0-100): "))
            if 0 <= nota <= 100:
                est['notas'].append(nota)
                print(f"✓ Nota agregada. Promedio: {sum(est['notas'])/len(est['notas']):.2f}")
            else:
                print("Error: Nota debe estar 0-100")
        except ValueError:
            print("Error: Nota debe ser número")
    
    else:
        print("Error: Opción no válida")

def eliminar_estudiante(estudiantes):
    """Elimina un estudiante del sistema"""
    
    print("\n--- ELIMINAR ESTUDIANTE ---")
    
    try:
        id = int(input("ID a eliminar: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    for i, est in enumerate(estudiantes):
        if est['id'] == id:
            nombre = est['nombre']
            estudiantes.pop(i)
            print(f"✓ Estudiante '{nombre}' eliminado")
            return
    
    print(f"Error: No existe estudiante con ID {id}")

# ============================================================================
# NIVEL 3: FUNCIONES DE PRESENTACIÓN
# ============================================================================

def mostrar_encabezado():
    """Muestra encabezado del programa"""
    print("\n" + "=" * 70)
    print("SISTEMA DE REGISTRO DE ESTUDIANTES")
    print("=" * 70)

def mostrar_menu():
    """Muestra menú principal"""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar estudiante")
    print("2. Ver todos los estudiantes")
    print("3. Buscar estudiante")
    print("4. Actualizar estudiante")
    print("5. Eliminar estudiante")
    print("6. Ver estadísticas")
    print("7. Salir")

def mostrar_estudiante(est):
    """Muestra datos de un estudiante"""
    print(f"\nID: {est['id']}")
    print(f"Nombre: {est['nombre']}")
    print(f"Edad: {est['edad']} años")
    print(f"Email: {est['email']}")
    
    if est['notas']:
        promedio = sum(est['notas']) / len(est['notas'])
        print(f"Notas: {est['notas']}")
        print(f"Promedio: {promedio:.2f}")
    else:
        print("Notas: Sin registro")

def listar_estudiantes(estudiantes):
    """Muestra lista completa de estudiantes"""
    
    if not estudiantes:
        print("\nNo hay estudiantes registrados")
        return
    
    print("\n" + "-" * 70)
    print("LISTA DE ESTUDIANTES")
    print("-" * 70)
    
    for est in estudiantes:
        promedio_text = f"Prom: {sum(est['notas'])/len(est['notas']):.1f}" if est['notas'] else "Sin notas"
        print(f"ID: {est['id']:2d} | {est['nombre']:20s} | {est['edad']:2d} años | {promedio_text}")
    
    print("-" * 70)

def buscar_menu(estudiantes):
    """Menú de búsqueda"""
    
    print("\n--- BÚSQUEDA ---")
    print("1. Por ID")
    print("2. Por nombre")
    
    opcion = input("¿Cómo buscar? (1-2): ")
    
    if opcion == "1":
        try:
            id = int(input("ID a buscar: "))
            est = buscar_por_id(estudiantes, id)
            if est:
                mostrar_estudiante(est)
            else:
                print(f"No encontrado")
        except ValueError:
            print("Error: ID debe ser número")
    
    elif opcion == "2":
        nombre = input("Nombre a buscar: ")
        resultados = buscar_por_nombre(estudiantes, nombre)
        
        if resultados:
            print(f"\nEncontrados {len(resultados)} resultado(s):\n")
            for est in resultados:
                mostrar_estudiante(est)
                print()
        else:
            print("No encontrado")
    
    else:
        print("Error: Opción no válida")

def mostrar_estadisticas(estudiantes):
    """Muestra estadísticas generales"""
    
    if not estudiantes:
        print("\nNo hay datos para mostrar")
        return
    
    print("\n--- ESTADÍSTICAS ---")
    print(f"Total de estudiantes: {len(estudiantes)}")
    
    # Edad promedio
    suma_edades = sum(est['edad'] for est in estudiantes)
    promedio_edad = suma_edades / len(estudiantes)
    print(f"Edad promedio: {promedio_edad:.1f} años")
    
    # Edades mín y máx
    edades = [est['edad'] for est in estudiantes]
    print(f"Edad mínima: {min(edades)}")
    print(f"Edad máxima: {max(edades)}")
    
    # Estudiantes con notas
    con_notas = sum(1 for est in estudiantes if est['notas'])
    print(f"Estudiantes con calificaciones: {con_notas}")
    
    if con_notas > 0:
        todas_notas = []
        for est in estudiantes:
            todas_notas.extend(est['notas'])
        promedio_notas = sum(todas_notas) / len(todas_notas)
        print(f"Promedio general de notas: {promedio_notas:.2f}")

# ============================================================================
# NIVEL 4: FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """Función principal que orquesta el programa"""
    
    estudiantes = []
    proximo_id = 1
    
    mostrar_encabezado()
    
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona opción (1-7): ").strip()
        
        if opcion == "1":
            proximo_id = agregar_estudiante(estudiantes, proximo_id)
        
        elif opcion == "2":
            listar_estudiantes(estudiantes)
        
        elif opcion == "3":
            buscar_menu(estudiantes)
        
        elif opcion == "4":
            actualizar_estudiante(estudiantes)
        
        elif opcion == "5":
            eliminar_estudiante(estudiantes)
        
        elif opcion == "6":
            mostrar_estadisticas(estudiantes)
        
        elif opcion == "7":
            print("\n¡Gracias por usar el sistema!")
            print("=" * 70)
            break
        
        else:
            print("Error: Opción no válida. Intenta de nuevo.")

# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()
