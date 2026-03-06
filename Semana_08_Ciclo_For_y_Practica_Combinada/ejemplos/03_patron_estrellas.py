"""
PATRONES CON ESTRELLAS
======================
Programa que genera y muestra varios patrones visuales
usando ciclos for anidados.

Patrones:
1. Triángulo rectángulo
2. Triángulo invertido
3. Pirámide
4. Rombo
5. Cuadrado

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar ciclos for anidados para patrones
"""

print("=" * 70)
print("GENERADOR DE PATRONES CON ESTRELLAS")
print("=" * 70)

# ============================================================================
# Función auxiliar para mostrar patrón
# ============================================================================

def mostrar_menu():
    print("\n--- SELECCIONA UN PATRÓN ---")
    print("1. Triángulo Rectángulo")
    print("2. Triángulo Invertido")
    print("3. Pirámide")
    print("4. Rombo")
    print("5. Cuadrado")
    print("6. Salir")

# ============================================================================
# PATRÓN 1: Triángulo Rectángulo
# ============================================================================

def triangulo_rectangulo(n):
    print(f"\nTRIÁNGULO RECTÁNGULO ({n} filas):")
    print("-" * 40)
    
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end=" ")
        print()

# ============================================================================
# PATRÓN 2: Triángulo Invertido
# ============================================================================

def triangulo_invertido(n):
    print(f"\nTRIÁNGULO INVERTIDO ({n} filas):")
    print("-" * 40)
    
    for i in range(n, 0, -1):
        for j in range(i):
            print("*", end=" ")
        print()

# ============================================================================
# PATRÓN 3: Pirámide Centrada
# ============================================================================

def piramide(n):
    print(f"\nPIRÁMIDE CENTRADA ({n} filas):")
    print("-" * 40)
    
    for i in range(1, n + 1):
        # Espacios en blanco (para centrar)
        for j in range(n - i):
            print(" ", end=" ")
        
        # Estrellas
        for j in range(i):
            print("*", end=" ")
        print()

# ============================================================================
# PATRÓN 4: Rombo
# ============================================================================

def rombo(n):
    print(f"\nROMBO ({n} filas):")
    print("-" * 40)
    
    # Mitad superior
    for i in range(1, n + 1):
        # Espacios
        for j in range(n - i):
            print(" ", end=" ")
        
        # Estrellas
        for j in range(2 * i - 1):
            print("*", end="")
        print()
    
    # Mitad inferior
    for i in range(n - 1, 0, -1):
        # Espacios
        for j in range(n - i):
            print(" ", end=" ")
        
        # Estrellas
        for j in range(2 * i - 1):
            print("*", end="")
        print()

# ============================================================================
# PATRÓN 5: Cuadrado
# ============================================================================

def cuadrado(n):
    print(f"\nCUADRADO ({n}x{n}):")
    print("-" * 40)
    
    for i in range(n):
        for j in range(n):
            # Mostrar * solo en los bordes
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

# ============================================================================
# PROGRAMA PRINCIPAL
# ============================================================================

salir = False

while not salir:
    mostrar_menu()
    opcion = input("\nIngresa una opción (1-6): ").strip()
    
    if opcion == "1":
        try:
            n = int(input("¿Cuántas filas? (2-15): "))
            if 2 <= n <= 15:
                triangulo_rectangulo(n)
            else:
                print("Error: Ingresa un número entre 2 y 15")
        except ValueError:
            print("Error: Debes ingresar un número entero")
    
    elif opcion == "2":
        try:
            n = int(input("¿Cuántas filas? (2-15): "))
            if 2 <= n <= 15:
                triangulo_invertido(n)
            else:
                print("Error: Ingresa un número entre 2 y 15")
        except ValueError:
            print("Error: Debes ingresar un número entero")
    
    elif opcion == "3":
        try:
            n = int(input("¿Cuántas filas? (2-15): "))
            if 2 <= n <= 15:
                piramide(n)
            else:
                print("Error: Ingresa un número entre 2 y 15")
        except ValueError:
            print("Error: Debes ingresar un número entero")
    
    elif opcion == "4":
        try:
            n = int(input("¿Cuántas filas en mitad? (2-10): "))
            if 2 <= n <= 10:
                rombo(n)
            else:
                print("Error: Ingresa un número entre 2 y 10")
        except ValueError:
            print("Error: Debes ingresar un número entero")
    
    elif opcion == "5":
        try:
            n = int(input("¿Tamaño del lado? (3-15): "))
            if 3 <= n <= 15:
                cuadrado(n)
            else:
                print("Error: Ingresa un número entre 3 y 15")
        except ValueError:
            print("Error: Debes ingresar un número entero")
    
    elif opcion == "6":
        print("\n¡Gracias por usar el generador de patrones!")
        salir = True
    
    else:
        print("Error: Opción no válida. Ingresa 1-6")

print("=" * 70)
