"""
SEMANA 09 - EJEMPLO 02: Soluciones a los 5 Mini-Retos

Cada reto muestra:
1. Descripción del problema
2. Código completo
3. Salida esperada
"""

import math

print("\n" + "="*70)
print(" SOLUCIONES: 5 MINI-RETOS DE INGENIERÍA CIVIL")
print("="*70)

# ==============================================================================
# RETO 1: Volumen de Concreto para Columnas
# ==============================================================================

print("\n[RETO 1] VOLUMEN DE CONCRETO PARA COLUMNAS")
print("-" * 70)
print("""
Problema:
  8 columnas idénticas de 30cm × 30cm × 3.2m
  Densidad del concreto: 2400 kg/m³
  Precio: Q1500/m³
  
Calcular: Volumen total, peso total, costo total
""")

# Solución
numero_columnas = 8
base_cm = 30
altura_cm = 320  # 3.2 m
densidad = 2400  # kg/m³
precio_m3 = 1500  # Q/m³

# Cálculos
base_m = base_cm / 100
area_m2 = base_m ** 2
volumen_columna = area_m2 * (altura_cm / 100)
volumen_total = volumen_columna * numero_columnas
peso_total = volumen_total * densidad
costo_total = volumen_total * precio_m3

print("SOLUCIÓN:")
print(f"  Volumen por columna: {volumen_columna:.4f} m³")
print(f"  Volumen total: {volumen_total:.4f} m³")
print(f"  Peso total: {peso_total:,.1f} kg")
print(f"  Costo total: Q {costo_total:,.2f}")


# ==============================================================================
# RETO 2: Verificación de Especificación
# ==============================================================================

print("\n[RETO 2] VERIFICACIÓN DE ESPECIFICACIÓN")
print("-" * 70)
print("""
Problema:
  Especificación: f'c ≥ 210 kg/cm²
  Resultado: f'c = 245 kg/cm²
  
Verificar si cumple y reportar.
""")

# Solución - Caso 1
print("SOLUCIÓN - Caso 1 (245 kg/cm²):")
fc_requerido = 210
fc_prueba = 245

if fc_prueba >= fc_requerido:
    diferencia = fc_prueba - fc_requerido
    print(f"  ✓ CUMPLE")
    print(f"  Excede en {diferencia} kg/cm²")
else:
    falta = fc_requerido - fc_prueba
    print(f"  ✗ RECHAZADO")
    print(f"  Falta {falta} kg/cm²")

# Caso 2
print("\nSOLUCIÓN - Caso 2 (185 kg/cm²):")
fc_prueba = 185

if fc_prueba >= fc_requerido:
    diferencia = fc_prueba - fc_requerido
    print(f"  ✓ CUMPLE")
    print(f"  Excede en {diferencia} kg/cm²")
else:
    falta = fc_requerido - fc_prueba
    print(f"  ✗ RECHAZADO")
    print(f"  Falta {falta} kg/cm²")


# ==============================================================================
# RETO 3: Presupuesto con While
# ==============================================================================

print("\n[RETO 3] PRESUPUESTO TOTAL (WHILE LOOP)")
print("-" * 70)
print("""
Problema:
  5 materiales con costos diferentes
  Usar WHILE para acumular presupuesto
""")

# Solución
materiales = [1200, 850, 2100, 450, 1900]
presupuesto_total = 0
indice = 0

print("SOLUCIÓN:")
while indice < len(materiales):
    costo = materiales[indice]
    presupuesto_total += costo
    numero = indice + 1
    print(f"Material {numero}: Q {costo:>6,} | Total: Q {presupuesto_total:>7,}")
    indice += 1

print("-" * 70)
print(f"PRESUPUESTO TOTAL: Q {presupuesto_total:,}")


# ==============================================================================
# RETO 4: Tabla de Cargas (For Loop)
# ==============================================================================

print("\n[RETO 4] TABLA CARGA vs PROFUNDIDAD (FOR LOOP)")
print("-" * 70)
print("""
Problema:
  Generar tabla de profundidad vs carga
  Cargas de 5 a 15 toneladas
  Fórmula: Profundidad = 0.2 × Carga (m)
""")

# Solución
print("\nSOLUCIÓN:")
print("-" * 50)
print(f"{'Carga (T)':^15} | {'Profundidad (m)':^30}")
print("-" * 50)

for carga in range(5, 16):
    profundidad = 0.2 * carga
    print(f"{carga:^15.1f} | {profundidad:^30.2f}")

print("-" * 50)


# ==============================================================================
# RETO 5: Clasificación de Suelo
# ==============================================================================

print("\n[RETO 5] CLASIFICACIÓN DE SUELO")
print("-" * 70)
print("""
Problema:
  Índice de Plasticidad: 35%
  Humedad: 18%
  
Clasificar tipo de suelo y dar recomendación
""")

# Solución
indice_plasticidad = 35
humedad = 18

# Clasificación por plasticidad
if indice_plasticidad < 7:
    tipo_suelo = "Arena"
elif indice_plasticidad < 20:
    tipo_suelo = "Limo"
else:
    tipo_suelo = "Arcilla"

# Clasificación por humedad
if humedad > 20:
    estado = "Saturado"
elif humedad > 10:
    estado = "Húmedo"
else:
    estado = "Seco"

# Recomendación
if tipo_suelo == "Arcilla" and estado == "Saturado":
    recomendacion = "❌ No es apto para cimentación"
elif tipo_suelo == "Arena" and estado == "Seco":
    recomendacion = "✓ Excelente para cimentación"
else:
    recomendacion = "⚠️ Requiere análisis adicional"

print("SOLUCIÓN:")
print(f"  Índice de Plasticidad: {indice_plasticidad}%")
print(f"  Humedad: {humedad}%")
print(f"  Tipo de suelo: {tipo_suelo}")
print(f"  Estado: {estado}")
print(f"  Recomendación: {recomendacion}")


# ==============================================================================
# RESUMEN FINAL
# ==============================================================================

print("\n" + "="*70)
print(" RESUMEN DE CONCEPTOS USADOS")
print("="*70)

resumen = """
RETO 1:  Variables + Aritmética
         → Guardar medidas, hacer cálculos

RETO 2:  Variables + IF/ELSE
         → Verificar condiciones, tomar decisiones

RETO 3:  Lista + WHILE + Acumulador
         → Procesar múltiples valores

RETO 4:  FOR loop + Rango
         → Repetir acciones, generar series

RETO 5:  Múltiples IF/ELIF/ELSE
         → Decisiones complejas

TODOS JUNTOS:
→ El 80% de los programas de ingeniería civil usan estos conceptos
→ La Semana 10 enseña FUNCIONES para reutilizar este código
"""

print(resumen)
print("="*70)
