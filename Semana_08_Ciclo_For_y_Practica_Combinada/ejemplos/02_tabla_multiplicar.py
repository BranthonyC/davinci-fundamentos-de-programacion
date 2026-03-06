"""
GENERADOR DE TABLA DE MULTIPLICAR
==================================
Programa que genera y muestra la tabla de multiplicar de un número
de forma clara y formateada.

Características:
- Solicita número al usuario
- Valida entrada
- Muestra tabla formateada
- Incluye formato visual

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar ciclos for simples
"""

print("=" * 60)
print("GENERADOR DE TABLA DE MULTIPLICAR")
print("=" * 60)

# ============================================================================
# ENTRADA: Solicitar número y validar
# ============================================================================

numero_valido = False

while not numero_valido:
    try:
        numero = int(input("\nIngresa un número (1-20): "))
        
        if numero < 1 or numero > 20:
            print("Por favor, ingresa un número entre 1 y 20")
        else:
            numero_valido = True
    except ValueError:
        print("Error: Debes ingresar un número entero válido")

# ============================================================================
# PROCESAMIENTO: Generar tabla
# ============================================================================

print("\n" + "=" * 60)
print(f"TABLA DE MULTIPLICAR DEL {numero}")
print("=" * 60)

# Encabezado
print(f"\n{numero:>3} × Número = Resultado")
print("-" * 40)

# Generar tabla del 1 al 12
for multiplicador in range(1, 13):
    resultado = numero * multiplicador
    print(f"{numero:>3} × {multiplicador:>2} = {resultado:>4}")

# ============================================================================
# INFORMACIÓN ADICIONAL
# ============================================================================

print("\n" + "-" * 40)
print("INFORMACIÓN ADICIONAL:")

# Múltiplos especiales
print(f"\n× 1 = {numero} (identidad)")
print(f"× 10 = {numero * 10} (desplaza decimal)")
print(f"× 11 = {numero * 11} (patrón especial)")
print(f"× 12 = {numero * 12} (docena)")

# Suma de resultados
suma_total = 0
for i in range(1, 13):
    suma_total = suma_total + (numero * i)

print(f"\nSuma de todos los resultados: {suma_total}")
promedio = suma_total / 12
print(f"Promedio de resultados: {promedio:.2f}")

# ============================================================================
# TABLA ALTERNATIVA: Del 1 al 10 con formato
# ============================================================================

print("\n" + "=" * 60)
print("TABLA SIMPLIFICADA (1-10)")
print("=" * 60 + "\n")

for i in range(1, 11):
    resultado = numero * i
    # Mostrar en formato de operación
    print(f"{numero} × {i:2d} = {resultado:>4}", end="   ")
    
    # Salto de línea cada 3 operaciones
    if i % 3 == 0:
        print()

print("\n" + "=" * 60)
print("¡Tabla generada correctamente!")
print("=" * 60)
