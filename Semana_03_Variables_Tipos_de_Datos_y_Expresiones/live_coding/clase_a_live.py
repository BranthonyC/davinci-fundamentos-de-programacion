# ====================================
# LIVE CODING - CLASE A: Variables
# ====================================

# Paso 1: Definir variables simples
print("Paso 1: Variables simples")
print("-" * 40)

ancho = 10           # int
largo = 15           # int
diametro = 0.30      # float
proyecto = "Edificio Central"  # str
cumple_norma = True  # bool

print(f"Ancho: {ancho} (tipo: {type(ancho).__name__})")
print(f"Largo: {largo} (tipo: {type(largo).__name__})")
print(f"Diámetro: {diametro} (tipo: {type(diametro).__name__})")
print(f"Proyecto: {proyecto} (tipo: {type(proyecto).__name__})")
print(f"Cumple norma: {cumple_norma} (tipo: {type(cumple_norma).__name__})")

# Paso 2: Cálculos con variables
print("\n\nPaso 2: Cálculos")
print("-" * 40)

area = ancho * largo
print(f"Área: {area} m²")

import math
radio = diametro / 2
volumen_cilindro = math.pi * (radio ** 2) * 3.0
print(f"Volumen de columna: {volumen_cilindro:.4f} m³")

# Paso 3: Conversión de tipos
print("\n\nPaso 3: Conversión de tipos")
print("-" * 40)

texto_numero = "100"
numero = int(texto_numero)
print(f"'{texto_numero}' (str) → {numero} (int)")

decimal_str = "3.75"
decimal = float(decimal_str)
print(f"'{decimal_str}' (str) → {decimal} (float)")

# Paso 4: Operaciones con strings
print("\n\nPaso 4: Operaciones con strings")
print("-" * 40)

especificacion = " f'c 210"
titulo = proyecto + especificacion
print(f"Título: {titulo}")

# Paso 5: Formato bonito
print("\n\nPaso 5: Formato Profesional (f-strings)")
print("-" * 40)

precio = 3500000
print(f"Sin formato: {precio}")
print(f"Con formato: Q {precio:,.2f}")

area_grande = 1234.5678
print(f"Área: {area_grande:.2f} m²")

