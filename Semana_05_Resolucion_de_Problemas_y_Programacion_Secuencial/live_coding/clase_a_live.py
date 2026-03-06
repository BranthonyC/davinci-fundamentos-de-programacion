# ====================================================================
# CLASE EN VIVO - Semana 5, Clase A
# Tema: Método de Polya - Resolución de Problemas
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("MÉTODO DE POLYA - RESOLVER PROBLEMAS")
print("=" * 70 + "\n")

print("Problema: Una tienda vende productos a $10. Aplica 12% IVA.")
print("Los miembros pagan 10% descuento. Calcular precio final.\n")

# === PASO 1: ENTENDER EL PROBLEMA ===

print("PASO 1: ENTENDER")
print("-" * 70)

print("\n¿Qué DATOS tengo?")
print("  - Precio base: $10")
print("  - IVA: 12%")
print("  - Descuento miembros: 10%")

print("\n¿Qué NECESITO calcular?")
print("  - Precio con IVA")
print("  - Precio final (con descuento si es miembro)")
print("  - Total para N productos")

print("\n¿Qué ENTRARÉ como input?")
print("  - Cantidad de productos")
print("  - ¿Es miembro? (sí/no)")

# === PASO 2: CREAR PLAN ===

print("\n\n" + "=" * 70)
print("PASO 2: CREAR PLAN")
print("-" * 70)

print("\nFórmulas:")
print("  1. precio_con_iva = precio_base × (1 + 0.12)")
print("  2. Si es miembro:")
print("       precio_final = precio_con_iva × (1 - 0.10)")
print("     Si NO es miembro:")
print("       precio_final = precio_con_iva")
print("  3. total = precio_final × cantidad")

# === PASO 3: EJECUTAR ===

print("\n\n" + "=" * 70)
print("PASO 3: EJECUTAR")
print("-" * 70 + "\n")

# Datos fijos
PRECIO_BASE = 10
IVA = 0.12
DESCUENTO = 0.10

# Pedir entrada
cantidad = int(input("¿Cuántos productos? "))
es_miembro_texto = input("¿Es miembro? (si/no): ")
es_miembro = es_miembro_texto.lower() == "si"

# Cálculos
precio_con_iva = PRECIO_BASE * (1 + IVA)

if es_miembro:
    precio_final = precio_con_iva * (1 - DESCUENTO)
else:
    precio_final = precio_con_iva

total = precio_final * cantidad

# Mostrar resultados
print(f"\n{'Descripción':<20} {'Valor':<15} {'Cálculo'}")
print("-" * 50)
print(f"{'Precio base':<20} ${PRECIO_BASE:<14.2f}")
print(f"{'IVA':<20} ${precio_con_iva - PRECIO_BASE:<14.2f} (12%)")
print(f"{'Precio con IVA':<20} ${precio_con_iva:<14.2f}")
if es_miembro:
    print(f"{'Descuento':<20} ${precio_con_iva - precio_final:<14.2f} (10%)")
print(f"{'Precio unitario':<20} ${precio_final:<14.2f}")
print(f"{'Cantidad':<20} {cantidad:<15.0f}")
print("-" * 50)
print(f"{'TOTAL':<20} ${total:<14.2f}")

# === PASO 4: VERIFICAR ===

print("\n\n" + "=" * 70)
print("PASO 4: VERIFICAR")
print("-" * 70)

print("\nVerificación con ejemplo:")
print("  Si cantidad=1, es_miembro=False:")
print(f"    10 × 1.12 = {10 * 1.12}")
print(f"    Resultado: {precio_con_iva if not es_miembro else precio_final}")

print("\n  Si cantidad=1, es_miembro=True:")
print(f"    10 × 1.12 × 0.9 = {10 * 1.12 * 0.9:.2f}")

