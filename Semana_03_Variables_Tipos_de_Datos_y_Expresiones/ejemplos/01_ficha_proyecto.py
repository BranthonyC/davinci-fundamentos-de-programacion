# ================================================
# EJEMPLO 1: Ficha Técnica del Proyecto
# ================================================
# Usando 4 tipos de datos: int, float, str, bool

print("=" * 70)
print("FICHA TÉCNICA DEL PROYECTO")
print("=" * 70)

# ===== VARIABLES =====
# str (texto)
nombre_proyecto = "Condominio Laureles"
ubicacion = "Zona 10, Guatemala"
ingeniero = "Ing. María García"

# int (números enteros)
numero_pisos = 12
numero_unidades = 48
numero_parqueos = 60

# float (números decimales)
area_planta_tipica = 250.5  # m²
precio_por_m2 = 3500.0      # Quetzales
densidad_concreto = 2400.0  # kg/m³

# bool (verdadero/falso)
cumple_norma_sismica = True
certificado_ambiental = True

# ===== CÁLCULOS =====
area_total = area_planta_tipica * numero_pisos
costo_total = area_total * precio_por_m2
costo_por_unidad = costo_total / numero_unidades

# ===== MOSTRAR REPORTE =====
print(f"\nProyecto: {nombre_proyecto}")
print(f"Ubicación: {ubicacion}")
print(f"Ingeniero Responsable: {ingeniero}")

print("\n" + "-" * 70)
print("DATOS GENERALES")
print("-" * 70)
print(f"Número de pisos: {numero_pisos}")
print(f"Número de unidades: {numero_unidades}")
print(f"Número de parqueos: {numero_parqueos}")
print(f"Unidades por piso: {numero_unidades // numero_pisos}")

print("\n" + "-" * 70)
print("ESPECIFICACIONES TÉCNICAS")
print("-" * 70)
print(f"Área por planta: {area_planta_tipica:.2f} m²")
print(f"Área total: {area_total:,.2f} m²")
print(f"Cumple norma sísmica: {'✓ SÍ' if cumple_norma_sismica else '✗ NO'}")
print(f"Certificado ambiental: {'✓ SÍ' if certificado_ambiental else '✗ NO'}")

print("\n" + "-" * 70)
print("PRESUPUESTO")
print("-" * 70)
print(f"Costo por m²: Q {precio_por_m2:,.2f}")
print(f"Costo total: Q {costo_total:,.2f}")
print(f"Costo por unidad: Q {costo_por_unidad:,.2f}")

print("\n" + "-" * 70)
print("INFORMACIÓN ESTRUCTURAL")
print("-" * 70)
volumen_concreto_estimado = area_total * 0.30  # 30cm típico
peso_concreto = volumen_concreto_estimado * densidad_concreto
print(f"Volumen de concreto (estimado): {volumen_concreto_estimado:,.0f} m³")
print(f"Peso de concreto: {peso_concreto:,.0f} kg ({peso_concreto/1000:,.0f} toneladas)")

print("\n" + "=" * 70)

