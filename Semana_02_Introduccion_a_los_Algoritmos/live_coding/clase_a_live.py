# ================================================
# LIVE CODING - CLASE A: Mezcla de Concreto
# ================================================
# Demostración: Convertir algoritmo → Python

print("=" * 60)
print("ALGORITMO: MEZCLA DE CONCRETO")
print("=" * 60)

# Paso 1: Obtener f'c deseado
print("\nPaso 1: Obtener resistencia deseada")
f_c = float(input("¿Cuál es el f'c deseado (kg/cm²)? "))

# Paso 2: Determinar w/c según f'c
print("\nPaso 2: Determinar relación agua-cemento (w/c)")

if f_c <= 175:
    w_c = 0.60
    print(f"  f'c {f_c} <= 175 → w/c = {w_c}")
elif f_c <= 210:
    w_c = 0.57
    print(f"  f'c {f_c} <= 210 → w/c = {w_c}")
elif f_c <= 280:
    w_c = 0.50
    print(f"  f'c {f_c} <= 280 → w/c = {w_c}")
else:
    w_c = 0.45
    print(f"  f'c {f_c} > 280 → w/c = {w_c}")

# Paso 3: Obtener volumen
print("\nPaso 3: Obtener volumen a mezclar")
volumen = float(input("¿Cuántos metros cúbicos (m³)? "))

# Paso 4: Calcular materiales
print("\nPaso 4: Calcular cantidad de materiales")

agua = 180 * volumen  # litros/m³ × volumen
cemento = agua / w_c
arena = cemento * 2.5
grava = cemento * 4.0

print(f"  Agua: {agua:.0f} L ({agua:.0f} kg)")
print(f"  Cemento: {cemento:.0f} kg")
print(f"  Arena: {arena:.0f} kg")
print(f"  Grava: {grava:.0f} kg")

# Paso 5: Mostrar reporte
print("\n" + "=" * 60)
print("REPORTE DE MEZCLA")
print("=" * 60)
print(f"Resistencia (f'c): {f_c} kg/cm²")
print(f"Volumen: {volumen} m³")
print(f"Relación agua-cemento: {w_c}")
print(f"\nMateriales necesarios:")
print(f"  • Agua:    {agua:>10.0f} L")
print(f"  • Cemento: {cemento:>10.0f} kg")
print(f"  • Arena:   {arena:>10.0f} kg")
print(f"  • Grava:   {grava:>10.0f} kg")
print(f"  TOTAL:     {agua + cemento + arena + grava:>10.0f} kg")
print("=" * 60)

