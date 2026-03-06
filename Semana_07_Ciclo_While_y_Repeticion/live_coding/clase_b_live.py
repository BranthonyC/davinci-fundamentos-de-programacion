# ====================================================================
# CLASE EN VIVO - Semana 7, Clase B
# Tema: Juego "Adivina Mi Número"
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("JUEGO: ADIVINA MI NÚMERO")
print("=" * 70 + "\n")

# Para esta clase, el número es fijo (sin random)
numero_secreto = 42

print("Pienso en un número entre 1 y 100")
print("¡Intenta adivinarlo!\n")

adivinanzas = 0
numero_adivinado = False

while not numero_adivinado:
    intento = int(input("Adivina el número: "))
    adivinanzas += 1
    
    if intento < numero_secreto:
        print(f"  Pista: El número es MAYOR que {intento}")
    elif intento > numero_secreto:
        print(f"  Pista: El número es MENOR que {intento}")
    else:
        print(f"\n¡CORRECTO! El número era {numero_secreto}")
        numero_adivinado = True

print(f"Te tomó {adivinanzas} intentos")

if adivinanzas <= 3:
    print("¡Excelente! Eres muy perspicaz")
elif adivinanzas <= 7:
    print("¡Bien hecho!")
else:
    print("Necesitas practicar más")

