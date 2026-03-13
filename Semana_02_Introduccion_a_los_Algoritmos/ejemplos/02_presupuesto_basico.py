# ================================================
# EJEMPLO 2: Presupuesto Básico de Muro de Ladrillos
# ================================================

print("=" * 70)
print("CALCULADOR DE PRESUPUESTO - MURO DE LADRILLO")
print("=" * 70)

# Entrada de datos
largo = float(input("\nLargo del muro (m): "))
alto = float(input("Altura del muro (m): "))
espesor = float(input("Espesor (en unidades de ladrillo): "))  # 1 ladrillo = 14cm

# Constantes
precio_ladrillo = 3.50  # Quetzales por unidad
precio_cemento = 85.0   # Quetzales por saco
precio_arena = 120.0    # Quetzales por m³

# Cálculos
area_muro = largo * alto  # m²

# Cantidad de ladrillos (aproximadamente 50 ladrillos por m²)
cantidad_ladrillos = area_muro * 50 / espesor

# Mortero (mezcla de cemento y arena)
# Aprox 10 sacos de cemento por 100 m² y 4 m³ de arena
sacos_cemento = (area_muro / 100) * 10
volumen_arena = (area_muro / 100) * 4

# Costos
costo_ladrillos = cantidad_ladrillos * precio_ladrillo
costo_cemento = sacos_cemento * precio_cemento
costo_arena = volumen_arena * precio_arena
costo_mano_obra = area_muro * 150  # Q 150 por m² (aproximado)

costo_total = costo_ladrillos + costo_cemento + costo_arena + costo_mano_obra

# Reporte
print("\n" + "=" * 70)
print("ESPECIFICACIONES DEL MURO")
print("=" * 70)
print(f"Largo: {largo} m")
print(f"Alto: {alto} m")
print(f"Espesor: {espesor} unidades de ladrillo")
print(f"Área total: {area_muro:.2f} m²")

print("\n" + "=" * 70)
print("MATERIALES Y CANTIDADES")
print("=" * 70)
print(f"Ladrillos:       {cantidad_ladrillos:>10,.0f} unidades")
print(f"Cemento:         {sacos_cemento:>10,.1f} sacos")
print(f"Arena:           {volumen_arena:>10,.2f} m³")
print(f"Mano de obra:    {area_muro:>10,.2f} m²")

print("\n" + "=" * 70)
print("PRESUPUESTO (en Quetzales)")
print("=" * 70)
print(f"Ladrillos:       {costo_ladrillos:>15,.2f} Q")
print(f"Cemento:         {costo_cemento:>15,.2f} Q")
print(f"Arena:           {costo_arena:>15,.2f} Q")
print(f"Mano de obra:    {costo_mano_obra:>15,.2f} Q")
print("-" * 70)
print(f"COSTO TOTAL:     {costo_total:>15,.2f} Q")
print("=" * 70)

# Costo por unidad de área
costo_por_m2 = costo_total / area_muro
print(f"\nCosto por m²: Q {costo_por_m2:,.2f}")

print("\n" + "=" * 70)

