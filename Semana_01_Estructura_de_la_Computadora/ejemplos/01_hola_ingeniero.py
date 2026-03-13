# =====================================================
# EJEMPLO 1: Hola Ingeniero - Cálculo de Área
# =====================================================
# Muestra: print(), variables, operaciones

# Saludo
print("Hola Ingeniero Civil")

# Cálculo de área de una habitación rectangular
print("\n--- CÁLCULO DE ÁREA ---")

largo = 10  # metros
ancho = 15  # metros

print(f"Largo: {largo} m")
print(f"Ancho: {ancho} m")

area = largo * ancho
print(f"Área total: {area} m²")

# Cálculo de área con decimales
print("\n--- CÁLCULO CON DECIMALES ---")

largo_2 = 12.5  # metros
ancho_2 = 18.75  # metros
area_2 = largo_2 * ancho_2

print(f"Habitación 2: {largo_2} m × {ancho_2} m = {area_2:.2f} m²")

# Área total de ambas habitaciones
area_total = area + area_2
print(f"\nÁrea total de ambas habitaciones: {area_total:.2f} m²")

# Reporte formateado
print("\n" + "=" * 50)
print("REPORTE DE PROYECTO")
print("=" * 50)
print(f"Habitación 1: {area:.2f} m²")
print(f"Habitación 2: {area_2:.2f} m²")
print(f"TOTAL: {area_total:.2f} m²")
print("=" * 50)

