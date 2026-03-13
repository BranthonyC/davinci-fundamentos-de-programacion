# Validación de Dimensión
print("=== VALIDADOR DE DIMENSIÓN ===\n")

while True:
    try:
        dimension = float(input("Ingresa dimensión (m): "))
        if dimension <= 0:
            print("Error: Debe ser positivo")
            continue
        break
    except ValueError:
        print("Error: Ingresa un número válido")

print(f"Dimensión válida: {dimension} m")
