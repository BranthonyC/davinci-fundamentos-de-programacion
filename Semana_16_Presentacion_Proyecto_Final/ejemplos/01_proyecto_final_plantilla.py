"""
PLANTILLA DE PROYECTO FINAL: SISTEMA DE INVENTARIO DE TIENDA
=============================================================
Este es un ejemplo completo de proyecto final para estudiantes.
Sirve como inspiración para desarrollar su propio proyecto.

Características:
- Sistema CRUD de productos
- Carrito de compras
- Procesamiento de ventas
- Reportes
- Manejo de errores

Autor: Fundamentos de Programación
Propósito: Plantilla para proyecto final
"""

# ============================================================================
# NIVEL 1: CONSTANTES Y CONFIGURACIÓN
# ============================================================================

PRECIO_MINIMO = 1.0
PRECIO_MAXIMO = 1000000.0
CANTIDAD_MINIMA = 0
CANTIDAD_MAXIMA = 100000

# ============================================================================
# NIVEL 2: FUNCIONES DE VALIDACIÓN
# ============================================================================

def validar_nombre_producto(nombre):
    """Valida nombre del producto"""
    nombre = nombre.strip()
    if not nombre or len(nombre) < 2:
        return False, "Nombre debe tener al menos 2 caracteres"
    return True, nombre

def validar_precio(precio_str):
    """Valida precio del producto"""
    try:
        precio = float(precio_str)
        if precio < PRECIO_MINIMO or precio > PRECIO_MAXIMO:
            return False, f"Precio debe estar entre {PRECIO_MINIMO} y {PRECIO_MAXIMO}"
        return True, precio
    except ValueError:
        return False, "Precio debe ser un número"

def validar_cantidad(cantidad_str):
    """Valida cantidad"""
    try:
        cantidad = int(cantidad_str)
        if cantidad < CANTIDAD_MINIMA or cantidad > CANTIDAD_MAXIMA:
            return False, f"Cantidad debe estar entre {CANTIDAD_MINIMA} y {CANTIDAD_MAXIMA}"
        return True, cantidad
    except ValueError:
        return False, "Cantidad debe ser número entero"

# ============================================================================
# NIVEL 3: FUNCIONES CRUD
# ============================================================================

def crear_producto(id, nombre, precio, cantidad):
    """Crea diccionario de producto"""
    return {
        'id': id,
        'nombre': nombre,
        'precio': precio,
        'cantidad': cantidad,
        'ventas': 0,
        'ingresos': 0.0
    }

def agregar_producto(productos, proximo_id):
    """Agrega nuevo producto"""
    print("\n--- AGREGAR PRODUCTO ---\n")
    
    # Nombre
    while True:
        nombre_input = input("Nombre del producto: ")
        valido, resultado = validar_nombre_producto(nombre_input)
        if valido:
            nombre = resultado
            break
        print(f"Error: {resultado}")
    
    # Precio
    while True:
        precio_input = input("Precio (Q): ")
        valido, resultado = validar_precio(precio_input)
        if valido:
            precio = resultado
            break
        print(f"Error: {resultado}")
    
    # Cantidad
    while True:
        cantidad_input = input("Cantidad inicial: ")
        valido, resultado = validar_cantidad(cantidad_input)
        if valido:
            cantidad = resultado
            break
        print(f"Error: {resultado}")
    
    # Crear y agregar
    producto = crear_producto(proximo_id, nombre, precio, cantidad)
    productos.append(producto)
    
    print(f"\n✓ Producto '{nombre}' agregado")
    return proximo_id + 1

def buscar_producto_por_id(productos, id):
    """Busca producto por ID"""
    for prod in productos:
        if prod['id'] == id:
            return prod
    return None

def buscar_productos_por_nombre(productos, nombre):
    """Busca productos por nombre (parcial)"""
    resultado = []
    nombre_lower = nombre.lower()
    
    for prod in productos:
        if nombre_lower in prod['nombre'].lower():
            resultado.append(prod)
    
    return resultado

def procesar_venta(productos):
    """Procesa una venta"""
    print("\n--- PROCESAR VENTA ---\n")
    
    try:
        id_producto = int(input("ID del producto: "))
    except ValueError:
        print("Error: ID debe ser número")
        return
    
    producto = buscar_producto_por_id(productos, id_producto)
    if not producto:
        print("Error: Producto no encontrado")
        return
    
    print(f"Producto: {producto['nombre']}")
    print(f"Precio: Q{producto['precio']:.2f}")
    print(f"Stock: {producto['cantidad']} unidades")
    
    try:
        cantidad_venta = int(input("Cantidad a vender: "))
    except ValueError:
        print("Error: Cantidad debe ser número")
        return
    
    if cantidad_venta <= 0:
        print("Error: Cantidad debe ser mayor a 0")
        return
    
    if cantidad_venta > producto['cantidad']:
        print(f"Error: Solo hay {producto['cantidad']} unidades disponibles")
        return
    
    # Procesar venta
    monto = cantidad_venta * producto['precio']
    producto['cantidad'] -= cantidad_venta
    producto['ventas'] += cantidad_venta
    producto['ingresos'] += monto
    
    print(f"\n✓ Venta procesada")
    print(f"  Cantidad: {cantidad_venta}")
    print(f"  Monto: Q{monto:.2f}")
    print(f"  Stock restante: {producto['cantidad']}")

# ============================================================================
# NIVEL 4: FUNCIONES DE PRESENTACIÓN
# ============================================================================

def mostrar_encabezado():
    """Muestra encabezado"""
    print("\n" + "=" * 70)
    print("SISTEMA DE INVENTARIO - TIENDA")
    print("=" * 70)

def mostrar_menu():
    """Muestra menú principal"""
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar producto")
    print("2. Ver inventario")
    print("3. Buscar producto")
    print("4. Procesar venta")
    print("5. Ver reportes")
    print("6. Salir")

def mostrar_producto(producto):
    """Muestra detalles de producto"""
    print(f"\nID: {producto['id']}")
    print(f"Nombre: {producto['nombre']}")
    print(f"Precio: Q{producto['precio']:.2f}")
    print(f"Stock: {producto['cantidad']} unidades")
    print(f"Ventas: {producto['ventas']} unidades")
    print(f"Ingresos: Q{producto['ingresos']:.2f}")

def listar_productos(productos):
    """Muestra tabla de productos"""
    if not productos:
        print("\nNo hay productos")
        return
    
    print("\n" + "-" * 80)
    print(f"{'ID':<3} {'Nombre':<25} {'Precio':<10} {'Stock':<8} {'Ventas':<8}")
    print("-" * 80)
    
    for prod in productos:
        print(f"{prod['id']:<3} {prod['nombre']:<25} Q{prod['precio']:<9.2f} {prod['cantidad']:<8} {prod['ventas']:<8}")
    
    print("-" * 80)

def mostrar_reportes(productos):
    """Muestra reportes de ventas"""
    if not productos:
        print("\nNo hay datos")
        return
    
    print("\n--- REPORTES ---\n")
    
    # Resumen
    total_productos = len(productos)
    total_stock = sum(prod['cantidad'] for prod in productos)
    total_ingresos = sum(prod['ingresos'] for prod in productos)
    total_ventas = sum(prod['ventas'] for prod in productos)
    
    print(f"Total de productos: {total_productos}")
    print(f"Stock total: {total_stock} unidades")
    print(f"Total ventas: {total_ventas} unidades")
    print(f"Total ingresos: Q{total_ingresos:.2f}")
    
    # Producto más vendido
    if total_ventas > 0:
        mas_vendido = max(productos, key=lambda p: p['ventas'])
        print(f"\nProducto más vendido: {mas_vendido['nombre']} ({mas_vendido['ventas']} unidades)")
    
    # Producto con más ingresos
    if total_ingresos > 0:
        mas_ingreso = max(productos, key=lambda p: p['ingresos'])
        print(f"Producto con más ingresos: {mas_ingreso['nombre']} (Q{mas_ingreso['ingresos']:.2f})")

# ============================================================================
# NIVEL 5: FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """Función principal"""
    productos = []
    proximo_id = 1
    
    mostrar_encabezado()
    
    # Agregar algunos productos iniciales
    print("\nCargando productos iniciales...\n")
    
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona (1-6): ").strip()
        
        if opcion == "1":
            proximo_id = agregar_producto(productos, proximo_id)
        
        elif opcion == "2":
            listar_productos(productos)
        
        elif opcion == "3":
            nombre = input("\nNombre a buscar: ")
            resultados = buscar_productos_por_nombre(productos, nombre)
            
            if resultados:
                print(f"\nEncontrados {len(resultados)} resultado(s)\n")
                for prod in resultados:
                    mostrar_producto(prod)
            else:
                print("No encontrado")
        
        elif opcion == "4":
            procesar_venta(productos)
        
        elif opcion == "5":
            mostrar_reportes(productos)
        
        elif opcion == "6":
            print("\n¡Gracias por usar el sistema!")
            print("=" * 70 + "\n")
            break
        
        else:
            print("Error: Opción no válida")

# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()
