# ====================================================================
# CLASE EN VIVO - Semana 5, Clase B
# Tema: Calculadora IMC en Vivo - Construcción Completa
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("CALCULADORA DE IMC - CONSTRUCCIÓN COMPLETA")
print("=" * 70 + "\n")

print("IMC = Índice de Masa Corporal")
print("Fórmula: IMC = peso (kg) / (altura (m) ^ 2)\n")

# === PASO 1: Solicitar entrada ===

print("PASO 1: ENTRADA DE DATOS")
print("-" * 70 + "\n")

nombre = input("¿Cuál es tu nombre? ")
peso = float(input("¿Cuál es tu peso en kg? "))
altura = float(input("¿Cuál es tu altura en metros? (ej: 1.75) "))

print(f"\nDatos capturados:")
print(f"  Nombre: {nombre}")
print(f"  Peso: {peso} kg")
print(f"  Altura: {altura} m")

# === PASO 2: Calcular IMC ===

print("\n\nPASO 2: CÁLCULO")
print("-" * 70)

imc = peso / (altura ** 2)

print(f"\nIMC = {peso} / ({altura} ^ 2)")
print(f"IMC = {peso} / {altura ** 2:.4f}")
print(f"IMC = {imc:.2f}")

# === PASO 3: Clasificar ===

print("\n\nPASO 3: CLASIFICACIÓN")
print("-" * 70)

if imc < 18.5:
    categoria = "BAJO PESO"
    riesgo = "Alto"
elif imc < 25:
    categoria = "PESO NORMAL"
    riesgo = "Bajo"
elif imc < 30:
    categoria = "SOBREPESO"
    riesgo = "Moderado"
else:
    categoria = "OBESIDAD"
    riesgo = "Muy Alto"

print(f"\nIMC: {imc:.2f}")
print(f"Categoría: {categoria}")
print(f"Riesgo de salud: {riesgo}")

# === PASO 4: Recomendaciones ===

print("\n\nPASO 4: RECOMENDACIONES")
print("-" * 70)

print(f"\nRecomendación para {nombre}:")

if imc < 18.5:
    print("  - Aumenta la ingesta calórica")
    print("  - Consulta a un nutricionista")
elif imc < 25:
    print("  - ¡Excelente! Mantén tu peso")
    print("  - Continúa con actividad física")
else:
    print("  - Aumenta actividad física")
    print("  - Consulta a un nutricionista")
    print(f"  - Podrías bajar {int(peso * (imc - 25) / imc)} kg para llegar a peso normal")

# === TABLA DE REFERENCIA ===

print("\n\n" + "=" * 70)
print("TABLA DE REFERENCIA DE IMC")
print("=" * 70)

print("\nIMC < 18.5       → Bajo peso")
print("18.5 ≤ IMC < 25  → Peso normal")
print("25 ≤ IMC < 30    → Sobrepeso")
print("IMC ≥ 30         → Obesidad")

