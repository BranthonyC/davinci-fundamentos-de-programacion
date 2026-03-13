# ================================================
# EJEMPLO 1: Calculador de Mezcla de Concreto
# ================================================

print("=" * 70)
print("CALCULADOR DE MEZCLA DE CONCRETO - DISEÑO POR RESISTENCIA")
print("=" * 70)

# Tabla de referencia de mezcla
# Basada en normas guatemaltecas

mezclas = {
    175: {"w_c": 0.60, "agua": 180, "cemento": 300},
    210: {"w_c": 0.57, "agua": 180, "cemento": 315},
    280: {"w_c": 0.50, "agua": 190, "cemento": 380},
    350: {"w_c": 0.45, "agua": 200, "cemento": 444},
}

# Entrada
f_c = float(input("\nF'c deseado (175/210/280/350 kg/cm²): "))
volumen = float(input("Volumen (m³): "))

# Determinar mezcla más cercana
resistencias = list(mezclas.keys())
f_c_recomendado = min(resistencias, key=lambda x: abs(x - f_c))

mezcla = mezclas[f_c_recomendado]

# Cálculos
agua_total = mezcla["agua"] * volumen
cemento_total = mezcla["cemento"] * volumen
arena_total = cemento_total * 2.5
grava_total = cemento_total * 4.0

# Reporte
print("\n" + "=" * 70)
print("REPORTE DE MEZCLA")
print("=" * 70)
print(f"\nSolicitado: f'c = {f_c} kg/cm²")
print(f"Recomendado: f'c = {f_c_recomendado} kg/cm² (más cercano disponible)")
print(f"Volumen: {volumen} m³")
print(f"Relación agua-cemento (w/c): {mezcla['w_c']}")

print("\n" + "-" * 70)
print("MATERIALES POR METRO CÚBICO:")
print("-" * 70)
print(f"  Agua:    {mezcla['agua']:>6} L")
print(f"  Cemento: {mezcla['cemento']:>6} kg")
print(f"  Arena:   {mezcla['cemento']*2.5:>6.0f} kg (estimado)")
print(f"  Grava:   {mezcla['cemento']*4.0:>6.0f} kg (estimado)")

print("\n" + "-" * 70)
print("MATERIALES TOTALES PARA EL PROYECTO:")
print("-" * 70)
print(f"  Agua:    {agua_total:>10,.0f} L ({agua_total:>10,.0f} kg)")
print(f"  Cemento: {cemento_total:>10,.0f} kg")
print(f"  Arena:   {arena_total:>10,.0f} kg")
print(f"  Grava:   {grava_total:>10,.0f} kg")

peso_total = agua_total + cemento_total + arena_total + grava_total
print(f"  TOTAL:   {peso_total:>10,.0f} kg")

# Cálculo de sacos y costo
sacos_cemento = cemento_total / 42.5  # Saco estándar 42.5 kg
costo_por_m3 = 2500  # Q aproximado
costo_total = costo_por_m3 * volumen

print("\n" + "-" * 70)
print("INFORMACIÓN ADICIONAL:")
print("-" * 70)
print(f"  Sacos de cemento (42.5 kg): {sacos_cemento:,.0f}")
print(f"  Costo estimado (Q {costo_por_m3}/m³): Q {costo_total:,.2f}")

print("\n" + "=" * 70)

