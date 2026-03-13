# ====================================
# LIVE CODING - CLASE B: input() & Formato
# ====================================

# Paso 1: input() sin conversión (es str)
print("Paso 1: input() devuelve texto")
print("-" * 40)

nombre = input("¿Nombre del proyecto? ")
print(f"Recibimos: '{nombre}' (tipo: {type(nombre).__name__})")

# Paso 2: Conversión de tipos
print("\n\nPaso 2: Convertir strings a números")
print("-" * 40)

area_texto = input("Área (m²): ")
area = float(area_texto)
print(f"Ahora área es tipo {type(area).__name__}")

# Paso 3: Hacer cálculos
print("\n\nPaso 3: Cálculos con entrada del usuario")
print("-" * 40)

precio_m2 = float(input("Precio por m² (Q): "))
costo_total = area * precio_m2
print(f"Costo total sin formato: {costo_total}")

# Paso 4: Mostrar con formato profesional
print("\n\nPaso 4: Formato Profesional")
print("-" * 40)

print("\n" + "=" * 50)
print("REPORTE")
print("=" * 50)
print(f"Proyecto: {nombre}")
print(f"Área: {area:.2f} m²")
print(f"Precio/m²: Q {precio_m2:,.2f}")
print(f"TOTAL: Q {costo_total:,.2f}")
print("=" * 50)

# Paso 5: Información adicional
print("\n\nPaso 5: Cálculos adicionales")
print("-" * 40)

costo_overhead = costo_total * 0.20
costo_final = costo_total + costo_overhead

print(f"Subtotal: Q {costo_total:,.2f}")
print(f"Overhead (20%): Q {costo_overhead:,.2f}")
print(f"TOTAL CON OVERHEAD: Q {costo_final:,.2f}")

