# While - Verificación de Muestras
i = 0
aprobadas = 0

while i < 3:
    f_c = float(input(f"f'c muestra {i+1}: "))
    if f_c >= 210:
        aprobadas += 1
    i += 1

print(f"Aprobadas: {aprobadas}")
