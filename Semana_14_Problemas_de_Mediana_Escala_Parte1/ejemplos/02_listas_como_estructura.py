"""
DEMOSTRACIÓN: LISTAS COMO ESTRUCTURA DE DATOS
==============================================
Programa que demuestra operaciones comunes con listas en contextos
del mundo real (inventario de productos).

Operaciones:
- Crear lista
- Agregar elementos
- Buscar elementos
- Ordenar
- Filtrar
- Estadísticas

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar manejo práctico de listas
"""

# ============================================================================
# INICIALIZACIÓN: Crear lista de productos
# ============================================================================

# Estructura: Lista de diccionarios
productos = [
    {'id': 1, 'nombre': 'Laptop', 'precio': 12000, 'stock': 5},
    {'id': 2, 'nombre': 'Mouse', 'precio': 150, 'stock': 45},
    {'id': 3, 'nombre': 'Teclado', 'precio': 500, 'stock': 20},
    {'id': 4, 'nombre': 'Monitor', 'precio': 2500, 'stock': 8},
    {'id': 5, 'nombre': 'Cable USB', 'precio': 50, 'stock': 100},
]

print("=" * 70)
print("DEMOSTRACIÓN: LISTAS COMO ESTRUCTURA DE DATOS")
print("=" * 70)

# ============================================================================
# OPERACIÓN 1: VER INFORMACIÓN
# ============================================================================

print("\n--- OPERACIÓN 1: VER INFORMACIÓN BÁSICA ---\n")

print(f"Cantidad de productos en lista: {len(productos)}")
print(f"Primer producto: {productos[0]['nombre']}")
print(f"Último producto: {productos[-1]['nombre']}")

# ============================================================================
# OPERACIÓN 2: ITERAR SOBRE LISTA
# ============================================================================

print("\n--- OPERACIÓN 2: LISTAR TODOS LOS PRODUCTOS ---\n")

print(f"{'ID':<3} {'Nombre':<20} {'Precio':<10} {'Stock':<8}")
print("-" * 50)

for prod in productos:
    print(f"{prod['id']:<3} {prod['nombre']:<20} Q{prod['precio']:<9.2f} {prod['stock']:<8}")

# ============================================================================
# OPERACIÓN 3: BUSCAR ELEMENTO
# ============================================================================

print("\n--- OPERACIÓN 3: BUSCAR PRODUCTOS ---\n")

def buscar_por_id(lista, id):
    """Busca producto por ID"""
    for prod in lista:
        if prod['id'] == id:
            return prod
    return None

def buscar_por_nombre(lista, nombre):
    """Busca productos cuyo nombre contiene texto"""
    resultados = []
    nombre_lower = nombre.lower()
    
    for prod in lista:
        if nombre_lower in prod['nombre'].lower():
            resultados.append(prod)
    
    return resultados

# Buscar por ID
prod = buscar_por_id(productos, 3)
if prod:
    print(f"Producto encontrado por ID 3: {prod['nombre']}")
    print(f"  Precio: Q{prod['precio']}")
    print(f"  Stock: {prod['stock']}")

# Buscar por nombre parcial
print("\nProductos que contienen 'o':")
resultados = buscar_por_nombre(productos, 'o')
for prod in resultados:
    print(f"  - {prod['nombre']} (Q{prod['precio']})")

# ============================================================================
# OPERACIÓN 4: AGREGAR ELEMENTO
# ============================================================================

print("\n--- OPERACIÓN 4: AGREGAR PRODUCTO ---\n")

nuevo_producto = {'id': 6, 'nombre': 'Webcam', 'precio': 800, 'stock': 12}
productos.append(nuevo_producto)

print(f"Producto agregado: {nuevo_producto['nombre']}")
print(f"Cantidad total ahora: {len(productos)}")

# ============================================================================
# OPERACIÓN 5: MODIFICAR ELEMENTO
# ============================================================================

print("\n--- OPERACIÓN 5: MODIFICAR ELEMENTO ---\n")

# Aumentar precio del Mouse en 10%
for prod in productos:
    if prod['id'] == 2:
        precio_antiguo = prod['precio']
        prod['precio'] = precio_antiguo * 1.10
        print(f"Precio anterior de {prod['nombre']}: Q{precio_antiguo}")
        print(f"Precio nuevo de {prod['nombre']}: Q{prod['precio']:.2f}")

# ============================================================================
# OPERACIÓN 6: ELIMINAR ELEMENTO
# ============================================================================

print("\n--- OPERACIÓN 6: ELIMINAR ELEMENTO ---\n")

# Crear una nueva lista sin el Cable USB
productos_sin_cable = []

for prod in productos:
    if prod['id'] != 5:  # Excluir Cable USB
        productos_sin_cable.append(prod)

print(f"Productos antes: {len(productos)}")
print(f"Productos después: {len(productos_sin_cable)}")
print(f"Productos que se quitó: {len(productos) - len(productos_sin_cable)}")

# ============================================================================
# OPERACIÓN 7: CONTAR ELEMENTOS CON CONDICIÓN
# ============================================================================

print("\n--- OPERACIÓN 7: CONTAR ELEMENTOS CON CONDICIÓN ---\n")

# Contar productos con stock bajo (< 10)
bajo_stock = 0

for prod in productos:
    if prod['stock'] < 10:
        bajo_stock = bajo_stock + 1

print(f"Productos con stock bajo (< 10): {bajo_stock}")
print("Lista de productos con bajo stock:")

for prod in productos:
    if prod['stock'] < 10:
        print(f"  - {prod['nombre']}: {prod['stock']} unidades")

# ============================================================================
# OPERACIÓN 8: ORDENAR LISTA
# ============================================================================

print("\n--- OPERACIÓN 8: ORDENAR ---\n")

# Ordenar por precio (de menor a mayor)
print("Productos ordenados por precio (menor a mayor):\n")

productos_ordenados_precio = sorted(productos, key=lambda p: p['precio'])

for prod in productos_ordenados_precio:
    print(f"  Q{prod['precio']:7.2f} - {prod['nombre']}")

# Ordenar por nombre (alfabético)
print("\nProductos ordenados por nombre (A-Z):\n")

productos_ordenados_nombre = sorted(productos, key=lambda p: p['nombre'])

for prod in productos_ordenados_nombre:
    print(f"  {prod['nombre']}")

# Ordenar por stock (mayor a menor)
print("\nProductos ordenados por stock (mayor a menor):\n")

productos_ordenados_stock = sorted(productos, key=lambda p: p['stock'], reverse=True)

for prod in productos_ordenados_stock:
    print(f"  {prod['nombre']}: {prod['stock']} unidades")

# ============================================================================
# OPERACIÓN 9: CÁLCULOS ESTADÍSTICOS
# ============================================================================

print("\n--- OPERACIÓN 9: ESTADÍSTICAS ---\n")

# Precio promedio
precios = [prod['precio'] for prod in productos]
promedio_precio = sum(precios) / len(precios)

print(f"Precio promedio: Q{promedio_precio:.2f}")
print(f"Precio mínimo: Q{min(precios):.2f}")
print(f"Precio máximo: Q{max(precios):.2f}")

# Stock total
stock_total = sum(prod['stock'] for prod in productos)
print(f"\nStock total: {stock_total} unidades")

# Valor total del inventario
valor_total = sum(prod['precio'] * prod['stock'] for prod in productos)
print(f"Valor total del inventario: Q{valor_total:.2f}")

# ============================================================================
# OPERACIÓN 10: FILTRAR LISTA
# ============================================================================

print("\n--- OPERACIÓN 10: FILTRAR ---\n")

# Productos caros (> Q1000)
productos_caros = [prod for prod in productos if prod['precio'] > 1000]

print(f"Productos con precio > Q1000:")
for prod in productos_caros:
    print(f"  - {prod['nombre']}: Q{prod['precio']}")

# Productos en stock
productos_disponibles = [prod for prod in productos if prod['stock'] > 0]

print(f"\nProductos disponibles: {len(productos_disponibles)} de {len(productos)}")

print("\n" + "=" * 70)
print("Demostración completada")
print("=" * 70)
