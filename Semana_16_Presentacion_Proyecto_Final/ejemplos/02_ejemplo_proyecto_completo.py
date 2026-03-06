"""
EJEMPLO COMPLETO: SISTEMA DE BIBLIOTECA
========================================
Proyecto final de ejemplo con todas las características esperadas:
- CRUD completo y funcional
- Validación robusta
- Manejo de errores
- Estadísticas
- Código bien documentado y organizado

Características:
- Agregar libros
- Prestar/devolver libros
- Buscar libros
- Estadísticas de lectura
- Historial de transacciones

Autor: Fundamentos de Programación
Propósito: Ejemplo de proyecto final completo
"""

from datetime import datetime

# ============================================================================
# CONSTANTES
# ============================================================================

MAX_LIBROS_PRESTAMO = 3
MAX_DIAS_PRESTAMO = 14

# ============================================================================
# VALIDADORES
# ============================================================================

def validar_titulo(titulo):
    """Valida título del libro"""
    titulo = titulo.strip()
    if len(titulo) < 3:
        return False, "Título debe tener al menos 3 caracteres"
    return True, titulo

def validar_autor(autor):
    """Valida nombre del autor"""
    autor = autor.strip()
    if len(autor) < 3:
        return False, "Autor debe tener al menos 3 caracteres"
    return True, autor

def validar_isbn(isbn):
    """Valida ISBN"""
    isbn = isbn.strip()
    if len(isbn) < 10:
        return False, "ISBN debe tener al menos 10 caracteres"
    return True, isbn

# ============================================================================
# FUNCIONES CRUD
# ============================================================================

def crear_libro(id, titulo, autor, isbn, cantidad):
    """Crea diccionario de libro"""
    return {
        'id': id,
        'titulo': titulo,
        'autor': autor,
        'isbn': isbn,
        'cantidad_total': cantidad,
        'cantidad_disponible': cantidad,
        'prestamos': 0,
        'devoluciones': 0
    }

def crear_usuario(id, nombre, email):
    """Crea diccionario de usuario"""
    return {
        'id': id,
        'nombre': nombre,
        'email': email,
        'libros_prestados': [],
        'total_prestamos': 0
    }

def agregar_libro(libros, proximo_id):
    """Agrega nuevo libro"""
    print("\n--- AGREGAR LIBRO ---\n")
    
    # Validar título
    while True:
        titulo_input = input("Título: ")
        valido, resultado = validar_titulo(titulo_input)
        if valido:
            titulo = resultado
            break
        print(f"Error: {resultado}")
    
    # Validar autor
    while True:
        autor_input = input("Autor: ")
        valido, resultado = validar_autor(autor_input)
        if valido:
            autor = resultado
            break
        print(f"Error: {resultado}")
    
    # Validar ISBN
    while True:
        isbn_input = input("ISBN: ")
        valido, resultado = validar_isbn(isbn_input)
        if valido:
            isbn = resultado
            break
        print(f"Error: {resultado}")
    
    # Cantidad
    while True:
        try:
            cantidad = int(input("Cantidad de copias: "))
            if cantidad > 0:
                break
            print("Error: Cantidad debe ser mayor a 0")
        except ValueError:
            print("Error: Debe ser número")
    
    # Crear
    libro = crear_libro(proximo_id, titulo, autor, isbn, cantidad)
    libros.append(libro)
    
    print(f"\n✓ Libro '{titulo}' agregado\n")
    return proximo_id + 1

def buscar_libro_por_id(libros, id):
    """Busca libro por ID"""
    for libro in libros:
        if libro['id'] == id:
            return libro
    return None

def buscar_libros_por_titulo(libros, titulo):
    """Busca libros por título (parcial)"""
    resultado = []
    titulo_lower = titulo.lower()
    
    for libro in libros:
        if titulo_lower in libro['titulo'].lower():
            resultado.append(libro)
    
    return resultado

def prestar_libro(libros, usuarios):
    """Procesa préstamo de libro"""
    print("\n--- PRESTAR LIBRO ---\n")
    
    # Obtener usuario
    try:
        usuario_id = int(input("ID del usuario: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    usuario = None
    for u in usuarios:
        if u['id'] == usuario_id:
            usuario = u
            break
    
    if not usuario:
        print("Error: Usuario no existe")
        return
    
    # Verificar límite
    if len(usuario['libros_prestados']) >= MAX_LIBROS_PRESTAMO:
        print(f"Error: Usuario tiene límite de {MAX_LIBROS_PRESTAMO} libros")
        return
    
    # Obtener libro
    try:
        libro_id = int(input("ID del libro: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    libro = buscar_libro_por_id(libros, libro_id)
    if not libro:
        print("Error: Libro no encontrado")
        return
    
    if libro['cantidad_disponible'] <= 0:
        print("Error: No hay copias disponibles")
        return
    
    # Procesar préstamo
    libro['cantidad_disponible'] -= 1
    libro['prestamos'] += 1
    usuario['libros_prestados'].append({
        'libro_id': libro_id,
        'titulo': libro['titulo'],
        'fecha_prestamo': datetime.now().strftime('%Y-%m-%d'),
        'fecha_vencimiento': f"Vence en {MAX_DIAS_PRESTAMO} días"
    })
    usuario['total_prestamos'] += 1
    
    print(f"\n✓ Préstamo procesado")
    print(f"  Libro: {libro['titulo']}")
    print(f"  Usuario: {usuario['nombre']}")
    print(f"  Copias disponibles: {libro['cantidad_disponible']}")

def devolver_libro(libros, usuarios):
    """Procesa devolución de libro"""
    print("\n--- DEVOLVER LIBRO ---\n")
    
    # Usuario
    try:
        usuario_id = int(input("ID del usuario: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    usuario = None
    for u in usuarios:
        if u['id'] == usuario_id:
            usuario = u
            break
    
    if not usuario or not usuario['libros_prestados']:
        print("Error: Usuario no tiene libros prestados")
        return
    
    # Mostrar libros
    print("\nLibros prestados:")
    for i, prestamo in enumerate(usuario['libros_prestados']):
        print(f"{i+1}. {prestamo['titulo']}")
    
    try:
        indice = int(input("Número a devolver: ")) - 1
    except ValueError:
        print("Error: Debe ser número")
        return
    
    if indice < 0 or indice >= len(usuario['libros_prestados']):
        print("Error: Opción inválida")
        return
    
    # Procesar devolución
    prestamo = usuario['libros_prestados'][indice]
    libro = buscar_libro_por_id(libros, prestamo['libro_id'])
    
    if libro:
        libro['cantidad_disponible'] += 1
        libro['devoluciones'] += 1
    
    usuario['libros_prestados'].pop(indice)
    
    print(f"\n✓ Devolución procesada")
    print(f"  Libro: {prestamo['titulo']}")
    print(f"  Usuario: {usuario['nombre']}")

# ============================================================================
# PRESENTACIÓN
# ============================================================================

def mostrar_encabezado():
    """Muestra encabezado"""
    print("\n" + "=" * 70)
    print("SISTEMA DE BIBLIOTECA")
    print("=" * 70)

def mostrar_menu():
    """Muestra menú"""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar libro")
    print("2. Ver catálogo")
    print("3. Buscar libro")
    print("4. Registrar usuario")
    print("5. Prestar libro")
    print("6. Devolver libro")
    print("7. Ver estadísticas")
    print("8. Salir")

def listar_libros(libros):
    """Muestra tabla de libros"""
    if not libros:
        print("\nNo hay libros")
        return
    
    print("\n" + "-" * 90)
    print(f"{'ID':<3} {'Título':<35} {'Autor':<20} {'Disponible':<10}")
    print("-" * 90)
    
    for libro in libros:
        print(f"{libro['id']:<3} {libro['titulo']:<35} {libro['autor']:<20} {libro['cantidad_disponible']:<10}")
    
    print("-" * 90)

def registrar_usuario(usuarios, proximo_id_usuario):
    """Registra nuevo usuario"""
    print("\n--- REGISTRAR USUARIO ---\n")
    
    nombre = input("Nombre: ").strip()
    email = input("Email: ").strip()
    
    if not nombre or not email:
        print("Error: Los campos no pueden estar vacíos")
        return proximo_id_usuario
    
    usuario = crear_usuario(proximo_id_usuario, nombre, email)
    usuarios.append(usuario)
    
    print(f"\n✓ Usuario registrado (ID: {proximo_id_usuario})\n")
    return proximo_id_usuario + 1

def mostrar_estadisticas(libros, usuarios):
    """Muestra estadísticas"""
    if not libros and not usuarios:
        print("\nNo hay datos")
        return
    
    print("\n--- ESTADÍSTICAS ---\n")
    
    print("BIBLIOTECA:")
    print(f"  Total de títulos: {len(libros)}")
    
    total_ejemplares = sum(libro['cantidad_total'] for libro in libros)
    total_disponibles = sum(libro['cantidad_disponible'] for libro in libros)
    
    print(f"  Total de ejemplares: {total_ejemplares}")
    print(f"  Ejemplares disponibles: {total_disponibles}")
    print(f"  Ejemplares prestados: {total_ejemplares - total_disponibles}")
    
    if libros:
        total_prestamos = sum(libro['prestamos'] for libro in libros)
        print(f"  Total de préstamos: {total_prestamos}")
    
    print(f"\nUSUARIOS:")
    print(f"  Total de usuarios: {len(usuarios)}")
    
    si_hay_prestamos = sum(1 for u in usuarios if u['libros_prestados'])
    print(f"  Usuarios activos (con libros): {si_hay_prestamos}")

# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """Función principal"""
    libros = []
    usuarios = []
    proximo_id_libro = 1
    proximo_id_usuario = 1
    
    mostrar_encabezado()
    
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona (1-8): ").strip()
        
        if opcion == "1":
            proximo_id_libro = agregar_libro(libros, proximo_id_libro)
        
        elif opcion == "2":
            listar_libros(libros)
        
        elif opcion == "3":
            titulo = input("\nTítulo a buscar: ")
            resultados = buscar_libros_por_titulo(libros, titulo)
            
            if resultados:
                print(f"\nEncontrados {len(resultados)} resultado(s)\n")
                for libro in resultados:
                    print(f"ID: {libro['id']} | {libro['titulo']} por {libro['autor']}")
            else:
                print("No encontrado")
        
        elif opcion == "4":
            proximo_id_usuario = registrar_usuario(usuarios, proximo_id_usuario)
        
        elif opcion == "5":
            prestar_libro(libros, usuarios)
        
        elif opcion == "6":
            devolver_libro(libros, usuarios)
        
        elif opcion == "7":
            mostrar_estadisticas(libros, usuarios)
        
        elif opcion == "8":
            print("\n¡Gracias por usar la biblioteca!")
            print("=" * 70 + "\n")
            break
        
        else:
            print("Error: Opción no válida")

# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()
