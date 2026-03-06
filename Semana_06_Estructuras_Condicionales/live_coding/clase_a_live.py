# ====================================================================
# CLASE EN VIVO - Semana 6, Clase A
# Tema: Estructuras Condicionales (if/elif/else)
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("ESTRUCTURAS CONDICIONALES - CLASIFICADOR DE EDADES")
print("=" * 70 + "\n")

# === PASO 1: if simple ===

print("PASO 1: IF SIMPLE")
print("-" * 70)

edad = 5

if edad < 13:
    print("Eres joven")

# === PASO 2: if/else ===

print("\n\nPASO 2: IF/ELSE")
print("-" * 70)

edad = 20

if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")

# === PASO 3: if/elif/else ===

print("\n\nPASO 3: IF/ELIF/ELSE")
print("-" * 70)

edad = 15

if edad < 13:
    categoria = "Niño"
elif edad < 18:
    categoria = "Adolescente"
else:
    categoria = "Adulto"

print(f"Con {edad} años: {categoria}")

# === PASO 4: Múltiples elif ===

print("\n\nPASO 4: MÚLTIPLES ELIF")
print("-" * 70)

edad = 75

if edad <= 2:
    categoria = "Bebé"
elif edad <= 12:
    categoria = "Niño"
elif edad <= 17:
    categoria = "Adolescente"
elif edad <= 64:
    categoria = "Adulto"
else:
    categoria = "Senior"

print(f"Con {edad} años: {categoria}")

# === PASO 5: Entrada del usuario ===

print("\n\n" + "=" * 70)
print("PASO 5: ENTRADA DEL USUARIO")
print("=" * 70 + "\n")

su_edad = int(input("¿Cuántos años tienes? "))

if su_edad <= 2:
    clasificacion = "Bebé"
    descripcion = "Estás aprendiendo a moverte"
elif su_edad <= 12:
    clasificacion = "Niño"
    descripcion = "Estás en la escuela primaria"
elif su_edad <= 17:
    clasificacion = "Adolescente"
    descripcion = "Estás en cambios importantes"
elif su_edad <= 64:
    clasificacion = "Adulto"
    descripcion = "Eres responsable de tus decisiones"
else:
    clasificacion = "Senior"
    descripcion = "Tienes mucha experiencia de vida"

print(f"\nTu clasificación: {clasificacion}")
print(f"Descripción: {descripcion}")

# === PASO 6: Anidamiento ===

print("\n\n" + "=" * 70)
print("PASO 6: CONDICIONALES ANIDADAS (IF dentro de IF)")
print("=" * 70 + "\n")

edad = int(input("\n¿Cuántos años tienes? "))
tiene_licencia = input("¿Tienes licencia de conducir? (si/no): ").lower() == "si"

if edad >= 18:
    print("Eres mayor de edad")
    
    if tiene_licencia:
        print("Puedes conducir automóviles")
    else:
        print("Deberías obtener tu licencia")
else:
    print("Eres menor de edad")
    print("No puedes conducir aún")

