"""
CALCULADORA SIMPLE CON IF/ELIF/ELSE
====================================
Programa que realiza operaciones matemáticas básicas (+, -, *, /)
usando estructuras condicionales para seleccionar la operación.

Operaciones soportadas:
- Suma (+)
- Resta (-)
- Multiplicación (*)
- División (/)

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar condicionales para seleccionar opciones
"""

print("=" * 60)
print("CALCULADORA SIMPLE")
print("=" * 60)

# ============================================================================
# ENTRADA: Solicitar dos números y una operación
# ============================================================================

print("\nOperaciones disponibles: +, -, *, /")

# Pedir primer número
try:
    numero1 = float(input("\nIngresa el primer número: "))
except ValueError:
    print("Error: Debes ingresar un número válido.")
    exit()

# Pedir operación
operacion = input("Ingresa la operación (+, -, *, /): ")

# Pedir segundo número
try:
    numero2 = float(input("Ingresa el segundo número: "))
except ValueError:
    print("Error: Debes ingresar un número válido.")
    exit()

# ============================================================================
# PROCESAMIENTO: Ejecutar la operación correspondiente
# ============================================================================

# Variable para almacenar resultado
resultado = None
operacion_valida = True

# Estructura if-elif-else para seleccionar la operación
if operacion == "+":
    resultado = numero1 + numero2
    nombre_operacion = "Suma"

elif operacion == "-":
    resultado = numero1 - numero2
    nombre_operacion = "Resta"

elif operacion == "*":
    resultado = numero1 * numero2
    nombre_operacion = "Multiplicación"

elif operacion == "/":
    # Validación especial: no se puede dividir entre cero
    if numero2 == 0:
        print("\nError: No se puede dividir entre cero.")
        operacion_valida = False
    else:
        resultado = numero1 / numero2
        nombre_operacion = "División"

else:
    print(f"\nError: La operación '{operacion}' no es válida.")
    print("Operaciones válidas: +, -, *, /")
    operacion_valida = False

# ============================================================================
# SALIDA: Mostrar resultado si la operación fue válida
# ============================================================================

if operacion_valida and resultado is not None:
    print("\n" + "=" * 60)
    print("RESULTADO")
    print("=" * 60)
    
    # Mostrar operación de forma clara
    print(f"\nOperación: {nombre_operacion}")
    print(f"Expresión: {numero1} {operacion} {numero2}")
    
    # Mostrar resultado con varios formatos
    print(f"\nResultado: {resultado}")
    
    # Formato adicional para dos decimales
    if operacion == "/":
        print(f"Resultado (2 decimales): {resultado:.2f}")
        print(f"Resultado (4 decimales): {resultado:.4f}")
    else:
        print(f"Resultado (formato entero): {int(resultado)}")
    
    # Análisis adicional del resultado
    print("\n" + "-" * 60)
    print("INFORMACIÓN ADICIONAL:")
    
    # Determinar si resultado es positivo, negativo o cero
    if resultado > 0:
        print("El resultado es positivo.")
    elif resultado < 0:
        print("El resultado es negativo.")
    else:
        print("El resultado es cero.")
    
    # Información según el tipo de operación
    if operacion == "+":
        promedio = resultado / 2
        print(f"El promedio de los números es: {promedio:.2f}")
    
    elif operacion == "*":
        if numero1 != 0:
            cociente = resultado / numero1
            print(f"Resultado ÷ Primer número = {cociente:.2f}")
        if numero2 != 0:
            cociente = resultado / numero2
            print(f"Resultado ÷ Segundo número = {cociente:.2f}")
    
    elif operacion == "/":
        # Información sobre división
        print(f"El resultado es aproximadamente {resultado:.2f}")
        
        # Si los números son enteros, mostrar también la división entera
        if numero1 == int(numero1) and numero2 == int(numero2):
            cociente_entero = int(numero1) // int(numero2)
            residuo = int(numero1) % int(numero2)
            print(f"División entera: {cociente_entero} con residuo {residuo}")
    
    print("\n" + "=" * 60)

# ============================================================================
# OPCIONES AVANZADAS
# ============================================================================

print("\nTips de uso:")
print("- Para suma: ingresa +")
print("- Para resta: ingresa -")
print("- Para multiplicación: ingresa *")
print("- Para división: ingresa /")
print("\nNota: No se puede dividir entre cero.")
print("=" * 60)
