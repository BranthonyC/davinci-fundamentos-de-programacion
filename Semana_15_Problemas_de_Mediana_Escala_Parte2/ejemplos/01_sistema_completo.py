"""
SISTEMA COMPLETO DE REGISTRO DE ESTUDIANTES
=============================================
Versión mejorada y completa con todas las características,
validación robusta y manejo de errores.

Características:
- CRUD completo
- Búsqueda avanzada
- Estadísticas
- Manejo de errores
- Documentación

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar sistema completo de mediana escala
"""

# ============================================================================
# NIVEL 1: VALIDADORES
# ============================================================================

def validar_nombre(nombre):
    """Valida que nombre sea válido"""
    nombre = nombre.strip()
    if not nombre:
        return False, "Nombre no puede estar vacío"
    if not all(c.isalpha() or c.isspace() for c in nombre):
        return False, "Nombre solo puede contener letras"
    return True, nombre.title()

def validar_edad(edad_str):
    """Valida que edad sea número válido"""
    try:
        edad = int(edad_str)
        if edad < 5 or edad > 100:
            return False, "Edad debe estar entre 5 y 100"
        return True, edad
    except ValueError:
        return False, "Edad debe ser un número"

def validar_email(email):
    """Valida formato de email"""
    email = email.strip()
    if "@" not in email or "." not in email:
        return False, "Email debe contener @ y ."
    return True, email

# ============================================================================
# NIVEL 2: FUNCIONES CRUD
# ============================================================================

def crear_estudiante(id, nombre, edad, email):
    """Crea diccionario de estudiante"""
    return {
        'id': id,
        'nombre': nombre,
        'edad': edad,
        'email': email,
        'notas': [],
        'fecharegistro': __import__('datetime').datetime.now().strftime('%Y-%m-%d')
    }

def agregar_estudiante(estudiantes, proximo_id):
    """Agrega nuevo estudiante con validación completa"""
    print("\n--- AGREGAR ESTUDIANTE ---\n")
    
    # Validar nombre
    while True:
        nombre_input = input("Nombre completo: ")
        valido, resultado = validar_nombre(nombre_input)
        if valido:
            nombre = resultado
            break
        print(f"Error: {resultado}")
    
    # Validar edad
    while True:
        edad_input = input("Edad: ")
        valido, resultado = validar_edad(edad_input)
        if valido:
            edad = resultado
            break
        print(f"Error: {resultado}")
    
    # Validar email
    while True:
        email_input = input("Email: ")
        valido, resultado = validar_email(email_input)
        if valido:
            email = resultado
            break
        print(f"Error: {resultado}")
    
    # Crear y agregar
    est = crear_estudiante(proximo_id, nombre, edad, email)
    estudiantes.append(est)
    
    print(f"\n✓ Estudiante '{nombre}' agregado (ID: {proximo_id})")
    return proximo_id + 1

def buscar_por_id(estudiantes, id):
    """Busca estudiante por ID"""
    for est in estudiantes:
        if est['id'] == id:
            return est
    return None

def buscar_por_nombre(estudiantes, nombre):
    """Busca estudiantes cuyo nombre contiene patrón"""
    resultado = []
    nombre_lower = nombre.lower()
    
    for est in estudiantes:
        if nombre_lower in est['nombre'].lower():
            resultado.append(est)
    
    return resultado

def actualizar_notas(estudiantes):
    """Agrega nota a estudiante"""
    print("\n--- AGREGAR NOTA ---\n")
    
    try:
        id = int(input("ID del estudiante: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    est = buscar_por_id(estudiantes, id)
    if not est:
        print(f"Error: No existe estudiante con ID {id}")
        return
    
    try:
        nota = float(input("Calificación (0-100): "))
        if not (0 <= nota <= 100):
            print("Error: Nota debe estar entre 0 y 100")
            return
        
        est['notas'].append(nota)
        promedio = sum(est['notas']) / len(est['notas'])
        print(f"✓ Nota agregada. Nuevo promedio: {promedio:.2f}")
    
    except ValueError:
        print("Error: Nota debe ser un número")

def eliminar_estudiante(estudiantes):
    """Elimina estudiante del sistema"""
    print("\n--- ELIMINAR ESTUDIANTE ---\n")
    
    try:
        id = int(input("ID a eliminar: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    for i, est in enumerate(estudiantes):
        if est['id'] == id:
            nombre = est['nombre']
            
            # Confirmación
            confirmar = input(f"¿Estás seguro de eliminar a '{nombre}'? (s/n): ")
            if confirmar.lower() == 's':
                estudiantes.pop(i)
                print(f"✓ Estudiante eliminado")
            return
    
    print(f"Error: No existe estudiante con ID {id}")

# ============================================================================
# NIVEL 3: FUNCIONES DE PRESENTACIÓN
# ============================================================================

def mostrar_encabezado():
    """Muestra encabezado"""
    print("\n" + "=" * 70)
    print("SISTEMA DE REGISTRO DE ESTUDIANTES - VERSIÓN COMPLETA")
    print("=" * 70)

def mostrar_menu():
    """Muestra menú principal"""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar estudiante")
    print("2. Ver todos")
    print("3. Buscar")
    print("4. Agregar nota")
    print("5. Ver estadísticas")
    print("6. Listar por promedio")
    print("7. Salir")

def mostrar_estudiante(est):
    """Muestra datos de estudiante"""
    print(f"\n{'ID:':<15} {est['id']}")
    print(f"{'Nombre:':<15} {est['nombre']}")
    print(f"{'Edad:':<15} {est['edad']} años")
    print(f"{'Email:':<15} {est['email']}")
    print(f"{'Fecha Registro:':<15} {est['fecharegistro']}")
    
    if est['notas']:
        promedio = sum(est['notas']) / len(est['notas'])
        print(f"{'Notas:':<15} {est['notas']}")
        print(f"{'Promedio:':<15} {promedio:.2f}")
    else:
        print(f"{'Notas:':<15} Sin calificaciones")

def listar_estudiantes(estudiantes):
    """Muestra tabla de estudiantes"""
    if not estudiantes:
        print("\nNo hay estudiantes registrados")
        return
    
    print("\n" + "-" * 80)
    print(f"{'ID':<3} {'Nombre':<25} {'Edad':<5} {'Promedio':<12} {'Notas'}")
    print("-" * 80)
    
    for est in estudiantes:
        if est['notas']:
            prom = f"{sum(est['notas'])/len(est['notas']):.2f}"
        else:
            prom = "Sin notas"
        
        notas_text = f"{len(est['notas'])} notas"
        print(f"{est['id']:<3} {est['nombre']:<25} {est['edad']:<5} {prom:<12} {notas_text}")
    
    print("-" * 80)

def buscar_menu(estudiantes):
    """Menú de búsqueda"""
    print("\n--- BÚSQUEDA ---")
    print("1. Por ID")
    print("2. Por nombre")
    
    opcion = input("Selecciona (1-2): ")
    
    if opcion == "1":
        try:
            id = int(input("ID a buscar: "))
            est = buscar_por_id(estudiantes, id)
            if est:
                mostrar_estudiante(est)
            else:
                print("No encontrado")
        except ValueError:
            print("Error: ID debe ser número")
    
    elif opcion == "2":
        nombre = input("Nombre a buscar: ")
        resultados = buscar_por_nombre(estudiantes, nombre)
        
        if resultados:
            print(f"\nEncontrados {len(resultados)} resultado(s)\n")
            for est in resultados:
                mostrar_estudiante(est)
        else:
            print("No encontrado")
    
    else:
        print("Opción no válida")

def mostrar_estadisticas(estudiantes):
    """Muestra estadísticas del sistema"""
    if not estudiantes:
        print("\nNo hay datos para mostrar")
        return
    
    print("\n--- ESTADÍSTICAS ---\n")
    
    # Cantidad
    print(f"Total de estudiantes: {len(estudiantes)}")
    
    # Edades
    edades = [est['edad'] for est in estudiantes]
    print(f"Edad promedio: {sum(edades)/len(edades):.1f} años")
    print(f"Edad mínima: {min(edades)} años")
    print(f"Edad máxima: {max(edades)} años")
    
    # Calificaciones
    con_notas = sum(1 for est in estudiantes if est['notas'])
    print(f"\nEstudiantes con calificaciones: {con_notas}")
    
    if con_notas > 0:
        todas_notas = []
        for est in estudiantes:
            todas_notas.extend(est['notas'])
        
        promedio_gral = sum(todas_notas) / len(todas_notas)
        print(f"Promedio general: {promedio_gral:.2f}")
        print(f"Total de calificaciones registradas: {len(todas_notas)}")

def listar_por_promedio(estudiantes):
    """Muestra estudiantes ordenados por promedio"""
    if not estudiantes:
        print("\nNo hay estudiantes")
        return
    
    # Crear lista con promedios
    con_promedios = []
    for est in estudiantes:
        if est['notas']:
            promedio = sum(est['notas']) / len(est['notas'])
            con_promedios.append((est, promedio))
    
    if not con_promedios:
        print("\nNo hay estudiantes con calificaciones")
        return
    
    # Ordenar descendente
    con_promedios.sort(key=lambda x: x[1], reverse=True)
    
    print("\n--- ESTUDIANTES POR PROMEDIO (Mayor a Menor) ---\n")
    print(f"{'Lugar':<5} {'Nombre':<25} {'Promedio':<10}")
    print("-" * 45)
    
    for i, (est, prom) in enumerate(con_promedios, 1):
        print(f"{i:<5} {est['nombre']:<25} {prom:.2f}")

# ============================================================================
# NIVEL 4: FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """Función principal"""
    estudiantes = []
    proximo_id = 1
    
    mostrar_encabezado()
    
    while True:
        try:
            mostrar_menu()
            opcion = input("\nSelecciona (1-7): ").strip()
            
            if opcion == "1":
                proximo_id = agregar_estudiante(estudiantes, proximo_id)
            
            elif opcion == "2":
                listar_estudiantes(estudiantes)
            
            elif opcion == "3":
                buscar_menu(estudiantes)
            
            elif opcion == "4":
                actualizar_notas(estudiantes)
            
            elif opcion == "5":
                mostrar_estadisticas(estudiantes)
            
            elif opcion == "6":
                listar_por_promedio(estudiantes)
            
            elif opcion == "7":
                print("\n¡Gracias por usar el sistema!")
                print("=" * 70 + "\n")
                break
            
            else:
                print("Error: Opción no válida")
        
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego!")
            break
        except Exception as e:
            print(f"Error inesperado: {e}")

# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()
