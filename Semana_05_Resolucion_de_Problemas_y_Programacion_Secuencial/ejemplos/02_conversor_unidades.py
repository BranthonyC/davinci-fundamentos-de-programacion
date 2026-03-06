"""
CONVERSOR DE UNIDADES
======================
Programa que convierte entre diferentes unidades de medida:
- Kilómetros a Millas
- Kilogramos a Libras
- Celsius a Fahrenheit

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar programación secuencial con múltiples conversiones
"""

# ============================================================================
# SECCIÓN 1: CONVERSIÓN DE KILÓMETROS A MILLAS
# ============================================================================

print("=" * 60)
print("CONVERSOR DE UNIDADES")
print("=" * 60)

# Mostrar menú de opciones
print("\nSelecciona una conversión:")
print("1. Kilómetros a Millas")
print("2. Kilogramos a Libras")
print("3. Celsius a Fahrenheit")

opcion = input("\nIngresa el número de opción (1, 2 o 3): ")

# ============================================================================
# OPCIÓN 1: KILÓMETROS A MILLAS
# ============================================================================
if opcion == "1":
    print("\n--- Conversión: Kilómetros a Millas ---")
    
    # Entrada: solicitar kilómetros
    km = float(input("Ingresa la cantidad en kilómetros: "))
    
    # Procesamiento: aplicar fórmula de conversión
    # Fórmula: 1 km = 0.621371 millas
    millas = km * 0.621371
    
    # Salida: mostrar resultado con 2 decimales
    print(f"\n{km} km = {millas:.2f} millas")
    print(f"(Precisión: {millas:.6f} millas)")

# ============================================================================
# OPCIÓN 2: KILOGRAMOS A LIBRAS
# ============================================================================
elif opcion == "2":
    print("\n--- Conversión: Kilogramos a Libras ---")
    
    # Entrada: solicitar kilogramos
    kg = float(input("Ingresa la cantidad en kilogramos: "))
    
    # Procesamiento: aplicar fórmula de conversión
    # Fórmula: 1 kg = 2.20462 libras (pounds)
    libras = kg * 2.20462
    
    # Salida: mostrar resultado con 2 decimales
    print(f"\n{kg} kg = {libras:.2f} libras")
    print(f"(Precisión: {libras:.6f} libras)")

# ============================================================================
# OPCIÓN 3: CELSIUS A FAHRENHEIT
# ============================================================================
elif opcion == "3":
    print("\n--- Conversión: Celsius a Fahrenheit ---")
    
    # Entrada: solicitar grados Celsius
    celsius = float(input("Ingresa la temperatura en Celsius: "))
    
    # Procesamiento: aplicar fórmula de conversión
    # Fórmula: F = (C × 9/5) + 32
    fahrenheit = (celsius * 9 / 5) + 32
    
    # Salida: mostrar resultado con 2 decimales
    print(f"\n{celsius}°C = {fahrenheit:.2f}°F")
    print(f"(Precisión: {fahrenheit:.6f}°F)")

# ============================================================================
# CASO INVÁLIDO
# ============================================================================
else:
    print("\nError: Opción no válida. Por favor, elige 1, 2 o 3.")

# ============================================================================
# INFORMACIÓN ADICIONAL
# ============================================================================
print("\n" + "=" * 60)
print("Conversiones completadas. ¡Gracias por usar el conversor!")
print("=" * 60)

# Tabla de referencia rápida
print("\n--- TABLA DE REFERENCIA ---")
print("KILÓMETROS → MILLAS: multiplica por 0.621371")
print("KILOGRAMOS → LIBRAS: multiplica por 2.20462")
print("CELSIUS → FAHRENHEIT: (C × 9/5) + 32")
