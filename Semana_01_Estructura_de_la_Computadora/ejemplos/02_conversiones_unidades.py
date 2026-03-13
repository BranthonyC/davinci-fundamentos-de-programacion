# =====================================================
# EJEMPLO 2: Conversiones de Unidades
# =====================================================
# Aplicación: Materiales importados en pies, planos en metros

print("=" * 60)
print("CONVERTIDOR DE UNIDADES PARA INGENIERÍA CIVIL")
print("=" * 60)

# 1. PIES A METROS
print("\n1. LONGITUD: Pies → Metros")
print("-" * 60)
pies_1 = 100
metros_1 = pies_1 * 0.3048
print(f"{pies_1} pies = {metros_1:.4f} metros")

pies_2 = 50
metros_2 = pies_2 * 0.3048
print(f"{pies_2} pies = {metros_2:.4f} metros")

# 2. ACRES A METROS CUADRADOS
print("\n2. ÁREA: Acres → Metros Cuadrados")
print("-" * 60)
acres_1 = 1.0
m2_1 = acres_1 * 4046.86
print(f"{acres_1} acre = {m2_1:,.2f} m²")

acres_2 = 2.5
m2_2 = acres_2 * 4046.86
print(f"{acres_2} acres = {m2_2:,.2f} m²")

acres_3 = 5.0
m2_3 = acres_3 * 4046.86
print(f"{acres_3} acres = {m2_3:,.2f} m²")

# 3. kg/cm² A MPa (RESISTENCIA DEL CONCRETO)
print("\n3. RESISTENCIA: kg/cm² → MPa")
print("-" * 60)

f_prime_175 = 175
mpa_175 = f_prime_175 * 0.0981
print(f"f'c = {f_prime_175} kg/cm² = {mpa_175:.2f} MPa")

f_prime_210 = 210  # Norma mínima en Guatemala
mpa_210 = f_prime_210 * 0.0981
print(f"f'c = {f_prime_210} kg/cm² = {mpa_210:.2f} MPa")

f_prime_280 = 280
mpa_280 = f_prime_280 * 0.0981
print(f"f'c = {f_prime_280} kg/cm² = {mpa_280:.2f} MPa")

# 4. TONELADAS A KILOGRAMOS
print("\n4. MASA: Toneladas → Kilogramos")
print("-" * 60)

toneladas_1 = 5.0
kg_1 = toneladas_1 * 1000
print(f"{toneladas_1} toneladas = {kg_1:,.0f} kg")

toneladas_2 = 12.5
kg_2 = toneladas_2 * 1000
print(f"{toneladas_2} toneladas = {kg_2:,.0f} kg")

# 5. PULGADAS A CENTÍMETROS
print("\n5. MEDIDAS PEQUEÑAS: Pulgadas → Centímetros")
print("-" * 60)

pulgadas_1 = 12
cm_1 = pulgadas_1 * 2.54
print(f"{pulgadas_1} pulgadas = {cm_1:.2f} cm (1 pie)")

pulgadas_2 = 6
cm_2 = pulgadas_2 * 2.54
print(f"{pulgadas_2} pulgadas = {cm_2:.2f} cm (1/2 pie)")

print("\n" + "=" * 60)

