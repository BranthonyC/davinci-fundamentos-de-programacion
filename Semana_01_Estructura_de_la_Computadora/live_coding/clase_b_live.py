# =====================================================
# LIVE CODING - CLASE B: Calculadora de Ingeniería
# =====================================================
# Objetivo: Conversiones de unidades comunes + formato bonito

print("=" * 60)
print("CALCULADORA DE CONVERSIONES - INGENIERÍA CIVIL")
print("=" * 60)

# CONVERSIÓN 1: Pies a Metros
print("\n1. CONVERTIDOR: Pies → Metros")
print("-" * 60)
pies = 100
metros = pies * 0.3048
print(f"   {pies} pies = {metros:.4f} metros")

# CONVERSIÓN 2: Acres a Metros Cuadrados
print("\n2. CONVERTIDOR: Acres → Metros Cuadrados")
print("-" * 60)
acres = 2.5
metros_cuadrados = acres * 4046.86
print(f"   {acres} acres = {metros_cuadrados:,.2f} m²")

# CONVERSIÓN 3: kg/cm² a MPa
print("\n3. CONVERTIDOR: kg/cm² → MPa (Resistencia del Concreto)")
print("-" * 60)
resistencia_kg_cm2 = 210  # Norma mínima en Guatemala
resistencia_mpa = resistencia_kg_cm2 * 0.0981
print(f"   f'c = {resistencia_kg_cm2} kg/cm² = {resistencia_mpa:.2f} MPa")

# CONVERSIÓN 4: Toneladas a Kilogramos
print("\n4. CONVERTIDOR: Toneladas Métricas → Kilogramos")
print("-" * 60)
toneladas = 5.0
kilogramos = toneladas * 1000
print(f"   {toneladas} toneladas = {kilogramos:,.0f} kg")

# CONVERSIÓN 5: Galones (US) a Litros
print("\n5. CONVERTIDOR: Galones → Litros (Agua para mezcla)")
print("-" * 60)
galones = 50
litros = galones * 3.785
print(f"   {galones} galones = {litros:.2f} litros")

# BONUS: Ficha técnica de un proyecto simple
print("\n" + "=" * 60)
print("FICHA TÉCNICA DE PROYECTO")
print("=" * 60)

nombre_proyecto = "Urbanización El Sauce"
area_lote = 250.5  # m²
precio_por_m2 = 3500.0  # Quetzales
precio_total = area_lote * precio_por_m2

print(f"\nProyecto: {nombre_proyecto}")
print(f"Área del lote: {area_lote:.2f} m²")
print(f"Precio/m²: Q {precio_por_m2:,.2f}")
print(f"PRECIO TOTAL: Q {precio_total:,.2f}")

print("\n" + "=" * 60)

