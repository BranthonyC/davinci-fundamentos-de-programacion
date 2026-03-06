"""
SUMA Y PROMEDIO CON ACUMULADOR
===============================
Programa que solicita números al usuario hasta que ingrese 0,
luego calcula y muestra la suma, cantidad y promedio.

Demuestra:
- Patrón de lectura centinela (0 para terminar)
- Patrón acumulador (suma)
- Patrón contador (cantidad)
- Cálculos estadísticos básicos

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar ciclos while con acumuladores
"""

print("=" * 70)
print("CALCULADORA DE SUMA Y PROMEDIO")
print("=" * 70)

print("\nIngresa números enteros (ingresa 0 para terminar)")

# ============================================================================
# INICIALIZACIÓN DE VARIABLES ACUMULADORAS
# ============================================================================

suma = 0           # Acumulador de suma
cantidad = 0       # Contador de números
mayor = None       # Para almacenar número mayor
menor = None       # Para almacenar número menor

# ============================================================================
# CICLO: Lectura centinela (0 para terminar)
# ============================================================================

numero = int(input("\nIngresa un número (0 para terminar): "))

while numero != 0:
    # Acumular suma
    suma = suma + numero
    
    # Contar cantidad de números
    cantidad = cantidad + 1
    
    # Encontrar mayor
    if mayor is None or numero > mayor:
        mayor = numero
    
    # Encontrar menor
    if menor is None or numero < menor:
        menor = numero
    
    # Solicitar siguiente número
    numero = int(input("Ingresa un número (0 para terminar): "))

# ============================================================================
# PROCESAMIENTO: Calcular resultados
# ============================================================================

# Mostrar resultados
print("\n" + "=" * 70)
print("RESULTADOS")
print("=" * 70)

if cantidad == 0:
    print("\nNo ingresaste números.")
else:
    # Calcular promedio
    promedio = suma / cantidad
    
    # Mostrar estadísticas
    print(f"\nCantidad de números:    {cantidad}")
    print(f"Suma total:             {suma}")
    print(f"Promedio:               {promedio:.2f}")
    print(f"Número mayor:           {mayor}")
    print(f"Número menor:           {menor}")
    print(f"Rango (mayor-menor):    {mayor - menor}")
    
    # Información adicional
    print("\n" + "-" * 70)
    print("INFORMACIÓN ADICIONAL:")
    
    # Promedio móvil o promedio ponderado
    promedio_redondeado = round(promedio)
    print(f"Promedio (redondeado):  {promedio_redondeado}")
    
    # Desviación respecto al promedio
    diferencia_mayor = mayor - promedio
    diferencia_menor = promedio - menor
    print(f"Mayor está {diferencia_mayor:.2f} arriba del promedio")
    print(f"Menor está {diferencia_menor:.2f} abajo del promedio")
    
    # Suma de números positivos y negativos
    if suma > 0:
        print(f"\nLa suma total es positiva: +{suma}")
    elif suma < 0:
        print(f"\nLa suma total es negativa: {suma}")
    else:
        print(f"\nLa suma total es cero")
    
    # Mensajes personalizados
    print("\n" + "-" * 70)
    if cantidad == 1:
        print("Ingresaste solo 1 número")
    elif cantidad < 5:
        print(f"Ingresaste {cantidad} números (pocos)")
    elif cantidad < 20:
        print(f"Ingresaste {cantidad} números (moderado)")
    else:
        print(f"Ingresaste {cantidad} números (muchos!)")
    
    if promedio > 50:
        print("El promedio es relativamente alto")
    elif promedio > 0:
        print("El promedio es positivo")
    else:
        print("El promedio es negativo")

print("\n" + "=" * 70)
print("¡Gracias por usar la calculadora!")
print("=" * 70)
