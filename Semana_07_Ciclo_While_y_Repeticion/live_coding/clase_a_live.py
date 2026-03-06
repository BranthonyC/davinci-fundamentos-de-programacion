# ====================================================================
# CLASE EN VIVO - Semana 7, Clase A
# Tema: Ciclo While
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("CICLO WHILE - REPETICIÓN")
print("=" * 70 + "\n")

# === PASO 1: While simple ===

print("PASO 1: WHILE SIMPLE")
print("-" * 70)

print("\nContar del 1 al 5:")
contador = 1
while contador <= 5:
    print(f"  {contador}")
    contador += 1

# === PASO 2: While con incremento diferente ===

print("\n\nPASO 2: WHILE CON INCREMENTO")
print("-" * 70)

print("\nCuentas de 2 en 2 hasta 10:")
numero = 2
while numero <= 10:
    print(f"  {numero}")
    numero += 2

# === PASO 3: While regresivo ===

print("\n\nPASO 3: WHILE REGRESIVO (CUENTA HACIA ATRÁS)")
print("-" * 70)

print("\nCuenta regresiva desde 5:")
num = 5
while num >= 1:
    print(f"  {num}...")
    num -= 1
print("  ¡Despegue!")

# === PASO 4: While con condición compleja ===

print("\n\n" + "=" * 70)
print("PASO 4: ENTRADA DEL USUARIO - REPETIR HASTA CONDICIÓN")
print("=" * 70 + "\n")

contraseña_correcta = "python123"
intentos = 0
contraseña_ingresada = ""

while contraseña_ingresada != contraseña_correcta:
    contraseña_ingresada = input(f"Ingresa contraseña (intento {intentos + 1}): ")
    intentos += 1
    
    if contraseña_ingresada != contraseña_correcta:
        print("  Contraseña incorrecta")

print(f"¡Acceso concedido! Te tomó {intentos} intentos")

# === PASO 5: While con bandera (flag) ===

print("\n\n" + "=" * 70)
print("PASO 5: WHILE CON BANDERA")
print("=" * 70 + "\n")

continuar = True
contador = 0

while continuar:
    contador += 1
    print(f"Iteración {contador}")
    
    if contador >= 3:
        continuar = False

print("Loop terminado")

