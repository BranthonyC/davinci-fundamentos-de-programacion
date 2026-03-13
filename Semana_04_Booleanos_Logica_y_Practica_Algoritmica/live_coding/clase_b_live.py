# ====================================
# LIVE CODING - CLASE B: if/elif/else
# ====================================

print("Paso 1: if simple")
print("-" * 40)

f_c = 215
if f_c >= 210:
    print("✓ Concreto aprobado")

print("\n\nPaso 2: if/else")
print("-" * 40)

f_c = 200
if f_c >= 210:
    print("✓ Aprobado")
else:
    print("✗ Rechazado")

print("\n\nPaso 3: if/elif/else")
print("-" * 40)

f_c = float(input("f'c (kg/cm²): "))

if f_c < 175:
    print("Bajo - No recomendado")
elif f_c < 210:
    print("Estándar - Vivienda simple")
elif f_c < 280:
    print("Intermedio - Edificios")
else:
    print("Alto - Estructuras especiales")

print("\n\nPaso 4: Anidamiento")
print("-" * 40)

carga = 50000
capacidad = 75000
fs = capacidad / carga

if fs >= 1.5:
    if fs >= 2.0:
        print("✓ MUY SEGURO")
    else:
        print("✓ SEGURO")
else:
    print("✗ NO SEGURO")

