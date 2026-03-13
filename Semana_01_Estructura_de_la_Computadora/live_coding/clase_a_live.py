# =====================================================
# LIVE CODING - CLASE A: Primeras Líneas de Código
# =====================================================
# Objetivo: Demostrar print(), operaciones, y variables

# PASO 1: Saludar
# Resultado esperado: Hola Ingeniero
print("Hola Ingeniero")

# PASO 2: Operaciones matemáticas básicas
# Resultado esperado: 15
print(10 + 5)

# PASO 3: Calcular área de una habitación
# Resultado esperado: 150
largo = 10  # metros
ancho = 15  # metros
area = largo * ancho
print(area)

# PASO 4: Calcular volumen de una columna cilíndrica
# Fórmula: V = π × r² × h
# Resultado esperado: ~0.212 m³
import math

diametro = 0.30  # metros
altura = 3.0     # metros
radio = diametro / 2
volumen = math.pi * (radio ** 2) * altura
print(volumen)

# PASO 5: Mostrar reporte formateado
# Resultado esperado: mensaje bonito con valores
print(f"Una columna de {diametro}m de diámetro y {altura}m de altura")
print(f"tiene un volumen de {volumen:.4f} m³")

# BONUS: Calcular peso del concreto
densidad_concreto = 2400  # kg/m³
peso = volumen * densidad_concreto
print(f"Peso del concreto: {peso:.2f} kg ({peso/1000:.2f} toneladas)")

