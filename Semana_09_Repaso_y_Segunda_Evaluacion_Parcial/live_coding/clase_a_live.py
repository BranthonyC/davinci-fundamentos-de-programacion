"""
SEMANA 09 - CLASE A: LIVE CODING - REPASO INTERACTIVO

5 Mini programas de ingeniería civil para construir EN VIVO

Instructor: codigo estos programas paso a paso con los estudiantes
Estudiantes: copian, entienden, modifican números
"""

# ==============================================================================
# PROGRAMA 1: Volumen de Columna (Variables y Aritmética)
# ==============================================================================

print("\n" + "="*60)
print("PROGRAMA 1: VOLUMEN DE COLUMNA")
print("="*60)

# Dimensiones de la columna (en centímetros)
base_cm = 30
altura_cm = 320  # 3.2 m en centímetros

# Calcular área de la base
area_base_cm2 = base_cm * base_cm
print(f"Área de la base: {area_base_cm2} cm²")

# Calcular volumen
volumen_cm3 = area_base_cm2 * altura_cm
print(f"Volumen: {volumen_cm3} cm³")

# Convertir a metros cúbicos
volumen_m3 = volumen_cm3 / 1_000_000  # 1 m³ = 1,000,000 cm³
print(f"Volumen: {volumen_m3} m³")

# Calcular peso (densidad del concreto = 2400 kg/m³)
densidad = 2400
peso_kg = volumen_m3 * densidad
print(f"Peso: {peso_kg} kg")

# Calcular costo
precio_por_m3 = 1500  # Q por m³
costo = volumen_m3 * precio_por_m3
print(f"Costo: Q {costo:,.2f}")


# ==============================================================================
# PROGRAMA 2: Verificación de Especificación (Condicionales)
# ==============================================================================

print("\n" + "="*60)
print("PROGRAMA 2: VERIFICACIÓN DE ESPECIFICACIÓN")
print("="*60)

# Datos de la especificación y prueba
fc_especificacion = 210  # kg/cm² - lo que requiere el proyecto
fc_prueba = 245          # kg/cm² - lo que obtuvo el laboratorio

print(f"Especificación requerida: {fc_especificacion} kg/cm²")
print(f"Resultado de prueba: {fc_prueba} kg/cm²")

# Verificación
if fc_prueba >= fc_especificacion:
    diferencia = fc_prueba - fc_especificacion
    porcentaje = (diferencia / fc_especificacion) * 100
    print(f"✓ CUMPLE especificación")
    print(f"  Excede en {diferencia} kg/cm² ({porcentaje:.1f}%)")
else:
    falta = fc_especificacion - fc_prueba
    print(f"✗ NO CUMPLE especificación")
    print(f"  Falta {falta} kg/cm²")


# ==============================================================================
# PROGRAMA 3: Presupuesto Acumulado (While Loop)
# ==============================================================================

print("\n" + "="*60)
print("PROGRAMA 3: PRESUPUESTO ACUMULADO (WHILE)")
print("="*60)

# Lista de costos de materiales
materiales = [1200, 850, 2100, 450, 1900]

# Acumular con WHILE
presupuesto_total = 0
indice = 0

print("\nDesglose de materiales:")
print("-" * 50)

while indice < len(materiales):
    costo_material = materiales[indice]
    presupuesto_total += costo_material
    numero_material = indice + 1
    print(f"Material {numero_material}: Q {costo_material:>6,} | Total: Q {presupuesto_total:>7,}")
    indice += 1

print("-" * 50)
print(f"PRESUPUESTO TOTAL: Q {presupuesto_total:,}")


# ==============================================================================
# PROGRAMA 4: Tabla de Cargas (For Loop)
# ==============================================================================

print("\n" + "="*60)
print("PROGRAMA 4: TABLA CARGA vs PROFUNDIDAD (FOR)")
print("="*60)

print("\nTABLA: Carga de Columna vs Profundidad de Cimentación")
print("-" * 55)
print(f"{'Carga (T)':^12} | {'Profundidad (m)':^35}")
print("-" * 55)

for carga in range(5, 16):  # Cargas de 5 a 15 toneladas
    # Fórmula ficticia pero realista: P = 0.2 × C
    profundidad = 0.2 * carga
    print(f"{carga:^12} | {profundidad:^35.2f}")

print("-" * 55)


# ==============================================================================
# PROGRAMA 5: Clasificación de Suelos (Múltiples Condicionales)
# ==============================================================================

print("\n" + "="*60)
print("PROGRAMA 5: CLASIFICACIÓN DE SUELO")
print("="*60)

# Datos del análisis de suelo
indice_plasticidad = 35   # %
humedad = 18              # %

print(f"\nDatos del suelo:")
print(f"  Índice de Plasticidad: {indice_plasticidad}%")
print(f"  Humedad: {humedad}%")

# Clasificación por plasticidad
print("\nClasificación:")
if indice_plasticidad < 7:
    tipo_suelo = "Arena"
elif indice_plasticidad < 20:
    tipo_suelo = "Limo"
else:
    tipo_suelo = "Arcilla"

print(f"  Tipo de suelo: {tipo_suelo}")

# Clasificación por humedad
if humedad > 20:
    estado = "Saturado"
elif humedad > 10:
    estado = "Húmedo"
else:
    estado = "Seco"

print(f"  Estado de humedad: {estado}")

# Recomendación basada en clasificación combinada
print("\nRecomendación para cimentación:")
if tipo_suelo == "Arcilla" and estado == "Saturado":
    recomendacion = "❌ NO APTO - Requiere mejora de suelo o drenaje"
elif tipo_suelo == "Arena" and estado == "Seco":
    recomendacion = "✓ EXCELENTE - Apto para cimentación directa"
elif tipo_suelo == "Limo":
    recomendacion = "⚠️  MODERADO - Requiere análisis adicional"
else:
    recomendacion = "⚠️  Requiere análisis de laboratorio adicional"

print(f"  {recomendacion}")

print("\n" + "="*60)
print("FIN DE LIVE CODING - CLASE A")
print("="*60)
