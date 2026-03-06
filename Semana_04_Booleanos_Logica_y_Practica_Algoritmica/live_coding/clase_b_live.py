# ====================================================================
# CLASE EN VIVO - Semana 4, Clase B
# Tema: Validador de Contraseña
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("VALIDADOR DE CONTRASEÑA - EXPRESIONES BOOLEANAS COMPLEJAS")
print("=" * 70 + "\n")

print("Una contraseña SEGURA debe cumplir:")
print("  1. Mínimo 8 caracteres")
print("  2. Contener al menos un número")
print("  3. Contener al menos una mayúscula")
print("  4. NO contener espacios\n")

# === PASO 1: Contraseña de prueba ===

password = "Admin123"
print(f"Contraseña de prueba: '{password}'")

# === PASO 2: Verificar cada regla ===

print("\n" + "=" * 70)
print("VERIFICACIÓN DE REGLAS")
print("=" * 70)

# Regla 1: Longitud
longitud = len(password)
regla1 = longitud >= 8
print(f"\n1. Longitud >= 8")
print(f"   len('{password}') = {longitud}")
print(f"   {longitud} >= 8? {regla1}")

# Regla 2: Contiene número
regla2 = False
for char in password:
    if char.isdigit():
        regla2 = True
        print(f"\n2. Contiene números")
        print(f"   '{char}' es un número")
        break
if not regla2:
    print(f"\n2. Contiene números: False")

# Regla 3: Contiene mayúscula
regla3 = False
for char in password:
    if char.isupper():
        regla3 = True
        print(f"\n3. Contiene mayúsculas")
        print(f"   '{char}' es mayúscula")
        break
if not regla3:
    print(f"\n3. Contiene mayúsculas: False")

# Regla 4: Sin espacios
regla4 = " " not in password
print(f"\n4. Sin espacios")
print(f"   ' ' in '{password}'? {' ' in password}")
print(f"   Sin espacios? {regla4}")

# === PASO 3: Combinar todas las reglas ===

print("\n" + "=" * 70)
print("RESULTADO FINAL")
print("=" * 70)

es_valida = regla1 and regla2 and regla3 and regla4
print(f"\nRules: {regla1} AND {regla2} AND {regla3} AND {regla4}")
print(f"Es válida? {es_valida}")

if es_valida:
    print("\n✓ CONTRASEÑA VÁLIDA - ¡Bien hecho!")
else:
    print("\n✗ CONTRASEÑA INVÁLIDA - Problemas:")
    if not regla1:
        print(f"    - Necesita al menos 8 caracteres (tiene {longitud})")
    if not regla2:
        print(f"    - Debe contener números")
    if not regla3:
        print(f"    - Debe contener mayúsculas")
    if not regla4:
        print(f"    - No puede contener espacios")

# === PASO 4: Hacer interactivo ===

print("\n\n" + "=" * 70)
print("VERIFICA TU PROPIA CONTRASEÑA")
print("=" * 70 + "\n")

mi_password = input("Ingresa una contraseña: ")

# Verificar cada regla
regla1 = len(mi_password) >= 8
regla2 = any(c.isdigit() for c in mi_password)
regla3 = any(c.isupper() for c in mi_password)
regla4 = " " not in mi_password

es_valida = regla1 and regla2 and regla3 and regla4

print(f"\nVerificación de '{mi_password}':")
print(f"  Longitud >= 8: {regla1}")
print(f"  Números: {regla2}")
print(f"  Mayúsculas: {regla3}")
print(f"  Sin espacios: {regla4}")

if es_valida:
    print("\n✓ CONTRASEÑA VÁLIDA")
else:
    print("\n✗ CONTRASEÑA INVÁLIDA")

