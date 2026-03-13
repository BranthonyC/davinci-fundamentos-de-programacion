"""
SEMANA 09 - EJEMPLO 01: Repaso Completo

UN SOLO PROGRAMA que usa:
- Variables (datos del proyecto)
- Condicionales (verificación de especificaciones)
- While (acumulación de costos)
- For (tabla de resultados)

Contexto: Evaluación de una estructura completa
"""

import math

print("\n" + "="*70)
print(" EVALUACIÓN COMPLETA DE ESTRUCTURA - INGENIERÍA CIVIL")
print("="*70)

# ===== PARTE 1: VARIABLES Y ENTRADA DE DATOS =====
print("\n[1] DATOS DEL PROYECTO")
print("-" * 70)

# Dimensiones de la estructura
numero_columnas = 8
base_columna_cm = 30
altura_columna_m = 3.2
densidad_concreto = 2400  # kg/m³

# Especificaciones de resistencia
fc_requerido = 210  # kg/cm²
fc_prueba = 245    # kg/cm²

# Costos unitarios
precio_concreto_m3 = 1500  # Q
precio_acero_kg = 25       # Q/kg

print(f"Columnas: {numero_columnas} unidades")
print(f"Dimensión base: {base_columna_cm} cm × {base_columna_cm} cm")
print(f"Altura: {altura_columna_m} m")
print(f"f'c especificado: {fc_requerido} kg/cm²")
print(f"f'c obtenido: {fc_prueba} kg/cm²")

# ===== PARTE 2: CÁLCULOS INICIALES =====
print("\n[2] CÁLCULOS DE CONCRETO")
print("-" * 70)

# Convertir a metros
base_columna_m = base_columna_cm / 100
area_base_m2 = base_columna_m ** 2
volumen_columna_m3 = area_base_m2 * altura_columna_m
volumen_total_m3 = volumen_columna_m3 * numero_columnas

peso_columna_kg = volumen_columna_m3 * densidad_concreto
peso_total_kg = volumen_total_m3 * densidad_concreto

print(f"Volumen por columna: {volumen_columna_m3:.4f} m³")
print(f"Volumen total: {volumen_total_m3:.4f} m³")
print(f"Peso por columna: {peso_columna_kg:,.1f} kg")
print(f"Peso total: {peso_total_kg:,.1f} kg")

# ===== PARTE 3: VERIFICACIÓN DE ESPECIFICACIONES (IF/ELIF/ELSE) =====
print("\n[3] VERIFICACIÓN DE ESPECIFICACIONES")
print("-" * 70)

cumple_resistencia = fc_prueba >= fc_requerido

if cumple_resistencia:
    diferencia = fc_prueba - fc_requerido
    porcentaje = (diferencia / fc_requerido) * 100
    print(f"✓ RESISTENCIA CUMPLE")
    print(f"  f'c = {fc_prueba} kg/cm² ≥ {fc_requerido} kg/cm²")
    print(f"  Exceso: {diferencia} kg/cm² ({porcentaje:.1f}%)")
    estado_resistencia = "APROBADO"
else:
    falta = fc_requerido - fc_prueba
    print(f"✗ RESISTENCIA NO CUMPLE")
    print(f"  f'c = {fc_prueba} kg/cm² < {fc_requerido} kg/cm²")
    print(f"  Falta: {falta} kg/cm²")
    estado_resistencia = "RECHAZADO"

# Verificación de peso
peso_maximo_permitido = 10000  # kg por columna
peso_por_columna = peso_total_kg / numero_columnas

if peso_por_columna <= peso_maximo_permitido:
    print(f"✓ PESO CUMPLE ({peso_por_columna:,.1f} kg/columna)")
else:
    print(f"✗ PESO EXCEDE ({peso_por_columna:,.1f} kg/columna)")

# ===== PARTE 4: PRESUPUESTO CON WHILE (ACUMULACIÓN) =====
print("\n[4] PRESUPUESTO (Múltiples Partidas)")
print("-" * 70)

# Lista de costos de diferentes partidas
partidas_costos = {
    "Concreto": volumen_total_m3 * precio_concreto_m3,
    "Acero de refuerzo": peso_total_kg * 0.08 * precio_acero_kg,  # 8% del peso
    "Encofrado": numero_columnas * altura_columna_m * 4 * base_columna_m * 50,  # Q50/m²
    "Mano de obra": numero_columnas * 500,  # Q500 por columna
    "Imprevistos (5%)": 0  # Se calcula después
}

# Acumular con WHILE
presupuesto_subtotal = 0
indice_partida = 0
partidas_lista = list(partidas_costos.items())

while indice_partida < len(partidas_lista):
    nombre, costo = partidas_lista[indice_partida]
    if nombre != "Imprevistos (5%)":
        presupuesto_subtotal += costo
    indice_partida += 1

# Agregar imprevistos
partidas_costos["Imprevistos (5%)"] = presupuesto_subtotal * 0.05
presupuesto_total = presupuesto_subtotal + partidas_costos["Imprevistos (5%)"]

# Imprimir desglose
print("\nDesglose de costos:")
for nombre, costo in partidas_costos.items():
    print(f"  {nombre:.<35} Q {costo:>10,.2f}")

print("-" * 70)
print(f"  {'PRESUPUESTO TOTAL':.<35} Q {presupuesto_total:>10,.2f}")
print(f"  {'Costo por columna':.<35} Q {presupuesto_total / numero_columnas:>10,.2f}")
print(f"  {'Costo por m³ concreto':.<35} Q {presupuesto_total / volumen_total_m3:>10,.2f}")

# ===== PARTE 5: TABLA DE CARGAS (FOR LOOP) =====
print("\n[5] TABLA: PROFUNDIDAD DE CIMENTACIÓN VS CARGA")
print("-" * 70)

# Peso de cada columna en toneladas
peso_columna_toneladas = peso_columna_kg / 1000

print(f"\nCada columna pesa: {peso_columna_toneladas:.2f} toneladas")
print("\nTabla de profundidades requeridas (según carga):")
print("-" * 50)
print(f"{'Carga (T)':^15} | {'Profundidad (m)':^30}")
print("-" * 50)

for carga_ton in range(1, 11):
    # Fórmula ficticia: profundidad = 0.2 × carga (en metros)
    profundidad = 0.2 * carga_ton
    if carga_ton * 1000 <= peso_columna_kg:
        estado = "← Esta estructura"
    else:
        estado = ""
    print(f"{carga_ton:^15.1f} | {profundidad:^30.2f}  {estado}")

print("-" * 50)

# ===== RESUMEN FINAL =====
print("\n[6] RESUMEN EJECUTIVO")
print("=" * 70)

print(f"""
Proyecto: Estructuras de 8 columnas de concreto

DIMENSIONES:
  • Sección: {base_columna_cm}cm × {base_columna_cm}cm
  • Altura: {altura_columna_m}m
  • Número: {numero_columnas} unidades

ESTRUCTURA:
  • Volumen total: {volumen_total_m3:.4f} m³
  • Peso total: {peso_total_kg:,.1f} kg ({peso_columna_toneladas:.2f} T/columna)

CALIDAD:
  • Resistencia: {estado_resistencia}
  • f'c requerido: {fc_requerido} kg/cm² ✓ CUMPLE
  • f'c obtenido: {fc_prueba} kg/cm²

PRESUPUESTO:
  • Costo total: Q {presupuesto_total:,.2f}
  • Costo por columna: Q {presupuesto_total / numero_columnas:,.2f}
  • Costo por m³: Q {presupuesto_total / volumen_total_m3:,.2f}

RECOMENDACIÓN:
  ✓ La estructura CUMPLE todas las especificaciones.
  ✓ Presupuesto estimado: Q {presupuesto_total:,.2f}
""")

print("=" * 70)
