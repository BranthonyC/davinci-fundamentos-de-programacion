# ====================================================================
# CLASE EN VIVO - Semana 8, Clase A
# Tema: Ciclo For y range()
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("CICLO FOR - TABLAS DE MULTIPLICAR")
print("=" * 70 + "\n")

# === PASO 1: For simple con range() ===

print("PASO 1: FOR SIMPLE")
print("-" * 70)

print("\nContar del 1 al 5:")
for numero in range(1, 6):
    print(f"  {numero}")

# === PASO 2: Tabla de multiplicar de un número ===

print("\n\nPASO 2: TABLA DE UN NÚMERO")
print("-" * 70)

numero_tabla = 5
print(f"\nTabla del {numero_tabla}:")

for multiplicador in range(1, 11):
    resultado = numero_tabla * multiplicador
    print(f"  {numero_tabla} × {multiplicador:2d} = {resultado:3d}")

# === PASO 3: For anidado (loops dentro de loops) ===

print("\n\n" + "=" * 70)
print("PASO 3: FOR ANIDADO - TODAS LAS TABLAS")
print("=" * 70 + "\n")

print("Tablas de multiplicar del 1 al 10:\n")

for tabla in range(1, 11):
    print(f"Tabla del {tabla}:")
    
    for multiplicador in range(1, 11):
        resultado = tabla * multiplicador
        print(f"  {tabla} × {multiplicador:2d} = {resultado:3d}")
    
    print()  # Línea en blanco entre tablas

# === PASO 4: For con condiciones ===

print("\n\n" + "=" * 70)
print("PASO 4: FOR CON CONDICIONES")
print("=" * 70 + "\n")

print("Números pares del 1 al 20:")

for num in range(1, 21):
    if num % 2 == 0:
        print(f"  {num}")

