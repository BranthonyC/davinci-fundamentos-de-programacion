# Clasificador de Pendiente
print("=== CLASIFICADOR DE PENDIENTE ===\n")
altura = float(input("Altura (m): "))
distancia = float(input("Distancia (m): "))

pendiente = (altura / distancia) * 100

if pendiente < 5:
    tipo = "Plano"
elif pendiente < 15:
    tipo = "Suave"
elif pendiente < 30:
    tipo = "Moderado"
else:
    tipo = "Escarpado"

print(f"Pendiente: {pendiente:.1f}%")
print(f"Tipo: {tipo}")
