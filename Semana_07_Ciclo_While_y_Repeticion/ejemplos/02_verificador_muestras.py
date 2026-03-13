# Verificador de Muestras de Concreto
print("=== VERIFICADOR DE MUESTRAS ===\n")

contador = 0
aprobadas = 0

while contador < 3:
    f_c = float(input(f"Muestra {contador+1}, f'c (kg/cm²): "))
    if f_c >= 210:
        aprobadas += 1
    contador += 1

print(f"\nAprobadas: {aprobadas}/3")
