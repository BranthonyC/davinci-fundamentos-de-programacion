"""
SISTEMA DE PEDIDOS DE RESTAURANTE
==================================
Programa que simula un sistema de pedidos con menú,
calcula costos y aplica descuentos según el total.

Menú del Restaurante:
- Platos principales (500-800 Q)
- Bebidas (30-100 Q)
- Postres (75-150 Q)

Descuentos:
- Compra >= 250 Q: 5% descuento
- Compra >= 500 Q: 10% descuento
- Compra >= 1000 Q: 15% descuento

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar condicionales con datos del mundo real
"""

print("=" * 70)
print("BIENVENIDO AL RESTAURANTE 'LA BUENA MESA'")
print("=" * 70)

# ============================================================================
# DEFINICIÓN DEL MENÚ
# ============================================================================

print("\n--- MENÚ DEL RESTAURANTE ---\n")

# Platos principales
print("PLATOS PRINCIPALES:")
print("  1. Carne Asada              Q650")
print("  2. Pollo a la Crema         Q580")
print("  3. Filete de Pescado        Q750")
print("  4. Tacos de Carne           Q520")

# Bebidas
print("\nBEBIDAS:")
print("  5. Agua (500ml)             Q15")
print("  6. Refresco                 Q40")
print("  7. Jugo Natural             Q50")
print("  8. Vino Tinto (copa)        Q100")

# Postres
print("\nPOSTRES:")
print("  9. Flan                     Q75")
print(" 10. Pastel de Chocolate      Q120")
print(" 11. Helado Especial          Q90")

# ============================================================================
# ENTRADA: Seleccionar platos
# ============================================================================

print("\n" + "=" * 70)
print("REALIZA TUS PEDIDOS")
print("=" * 70)

total_venta = 0
cantidad_articulos = 0

# Inicializar lista para almacenar pedidos
pedido = []

# Definir menú con precios
menu = {
    1: ("Carne Asada", 650),
    2: ("Pollo a la Crema", 580),
    3: ("Filete de Pescado", 750),
    4: ("Tacos de Carne", 520),
    5: ("Agua", 15),
    6: ("Refresco", 40),
    7: ("Jugo Natural", 50),
    8: ("Vino Tinto", 100),
    9: ("Flan", 75),
    10: ("Pastel de Chocolate", 120),
    11: ("Helado Especial", 90),
}

# Permitir múltiples pedidos
seguir = True
while seguir:
    # Pedir número de artículo
    try:
        articulo = int(input("\nIngresa número de artículo (1-11) o 0 para terminar: "))
        
        if articulo == 0:
            seguir = False
        elif articulo in menu:
            cantidad = int(input(f"¿Cuántos? "))
            
            if cantidad > 0:
                nombre, precio = menu[articulo]
                subtotal = precio * cantidad
                total_venta += subtotal
                cantidad_articulos += cantidad
                
                # Guardar en pedido
                pedido.append((nombre, cantidad, precio, subtotal))
                
                print(f"  ✓ {nombre} x{cantidad} = Q{subtotal:.2f}")
            else:
                print("  Error: La cantidad debe ser mayor a 0")
        else:
            print("  Error: Número de artículo inválido")
    except ValueError:
        print("  Error: Debes ingresar un número")

# ============================================================================
# PROCESAMIENTO: Calcular descuentos y monto final
# ============================================================================

if total_venta > 0:
    # Determinar porcentaje de descuento según el total
    if total_venta >= 1000:
        descuento_porcentaje = 15
        razon_descuento = "¡Compra Grande! (≥Q1000)"
    elif total_venta >= 500:
        descuento_porcentaje = 10
        razon_descuento = "Descuento Especial (≥Q500)"
    elif total_venta >= 250:
        descuento_porcentaje = 5
        razon_descuento = "Compra Promocionada (≥Q250)"
    else:
        descuento_porcentaje = 0
        razon_descuento = "Sin descuento"
    
    # Calcular monto del descuento
    descuento = total_venta * (descuento_porcentaje / 100)
    
    # Calcular total final
    total_final = total_venta - descuento
    
    # ========================================================================
    # SALIDA: Mostrar recibo detallado
    # ========================================================================
    
    print("\n" + "=" * 70)
    print("RECIBO DE COMPRA - LA BUENA MESA")
    print("=" * 70)
    
    print("\nPEDIDOS REALIZADOS:")
    print("-" * 70)
    print(f"{'Artículo':<30} {'Qty':<5} {'Precio':<15} {'Subtotal':<15}")
    print("-" * 70)
    
    for nombre, cantidad, precio, subtotal in pedido:
        print(f"{nombre:<30} {cantidad:<5} Q{precio:<14.2f} Q{subtotal:.2f}")
    
    print("-" * 70)
    print(f"{'SUBTOTAL':<50} Q{total_venta:.2f}")
    
    # Mostrar descuento si aplica
    if descuento > 0:
        print(f"Descuento ({descuento_porcentaje}%) - {razon_descuento:<33} -Q{descuento:.2f}")
    
    print("=" * 70)
    print(f"{'TOTAL A PAGAR':<50} Q{total_final:.2f}")
    print("=" * 70)
    
    # Información adicional
    print(f"\nTotal de artículos: {cantidad_articulos}")
    print(f"Promedio por artículo: Q{total_final / cantidad_articulos:.2f}")
    
    if descuento > 0:
        ahorro_porcentaje = (descuento / total_venta) * 100
        print(f"\n¡Has ahorrado Q{descuento:.2f} ({ahorro_porcentaje:.1f}%) en esta compra!")
    
    # Mensaje personalizado según total
    print("\n" + "-" * 70)
    if total_final >= 1000:
        print("¡Gracias por esta generosa compra! Espero volver a verte pronto.")
    elif total_final >= 500:
        print("¡Excelente selección! Disfruta tu comida.")
    else:
        print("¡Gracias por tu visita! Vuelve pronto.")
    
else:
    print("\nNo realizaste ningún pedido.")

print("\n" + "=" * 70)
print("¡Buen provecho!")
print("=" * 70)
