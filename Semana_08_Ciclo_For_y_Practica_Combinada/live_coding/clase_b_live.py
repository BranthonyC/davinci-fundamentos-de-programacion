# ====================================================================
# CLASE EN VIVO - Semana 8, Clase B
# Tema: FizzBuzz
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("FIZZBUZZ - COMBINACIÓN DE TODO")
print("=" * 70 + "\n")

print("Reglas:")
print("  - Divisible por 3: 'Fizz'")
print("  - Divisible por 5: 'Buzz'")
print("  - Divisible por 3 y 5: 'FizzBuzz'")
print("  - Si no: el número\n")

# === PASO 1: Algoritmo para un número ===

print("PASO 1: FUNCIÓN PARA UN NÚMERO")
print("-" * 70)

numero_prueba = 15

print(f"\n¿Qué es {numero_prueba}?")

if numero_prueba % 3 == 0 and numero_prueba % 5 == 0:
    print(f"  {numero_prueba} es divisible por 3 y 5 → 'FizzBuzz'")
elif numero_prueba % 3 == 0:
    print(f"  {numero_prueba} es divisible por 3 → 'Fizz'")
elif numero_prueba % 5 == 0:
    print(f"  {numero_prueba} es divisible por 5 → 'Buzz'")
else:
    print(f"  {numero_prueba} no es divisible → '{numero_prueba}'")

# === PASO 2: FizzBuzz del 1 al 30 ===

print("\n\n" + "=" * 70)
print("PASO 2: FIZZBUZZ DEL 1 AL 30")
print("=" * 70 + "\n")

for n in range(1, 31):
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz", end="  ")
    elif n % 3 == 0:
        print("Fizz", end="  ")
    elif n % 5 == 0:
        print("Buzz", end="  ")
    else:
        print(n, end="  ")
    
    # Salto de línea cada 10 números
    if (n + 1) % 10 == 0:
        print()

# === PASO 3: FizzBuzz del 1 al 100 ===

print("\n\n" + "=" * 70)
print("PASO 3: FIZZBUZZ COMPLETO (1-100)")
print("=" * 70 + "\n")

resultados = []

for numero in range(1, 101):
    if numero % 3 == 0 and numero % 5 == 0:
        resultados.append("FizzBuzz")
    elif numero % 3 == 0:
        resultados.append("Fizz")
    elif numero % 5 == 0:
        resultados.append("Buzz")
    else:
        resultados.append(str(numero))

# Mostrar de 10 en 10
for i in range(0, 100, 10):
    fila = resultados[i:i+10]
    print("  ".join(f"{item:>8}" for item in fila))

