# Clasificador de Suelos por Propiedades
print("=== CLASIFICADOR DE SUELOS ===\n")
ip = float(input("Índice de plasticidad: "))
humedad = float(input("Humedad (%): "))

if ip < 15:
    tipo = "Arena"
    fundación = "Zapatas"
elif ip < 30:
    tipo = "Limo"
    fundación = "Zapatas reforzadas"
else:
    tipo = "Arcilla"
    fundación = "Pilas o pilotes"

print(f"\nTipo: {tipo}")
print(f"Fundación: {fundación}")
