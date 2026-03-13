# Zona Sísmica de Guatemala
print("=== CLASIFICADOR DE ZONA SÍSMICA ===\n")
municipio = input("Municipio: ").title()

if municipio in ["Petén Central", "Izabal"]:
    zona = 1
elif municipio in ["Alta Verapaz", "Quiché"]:
    zona = 2
elif municipio in ["Guatemala", "Sacatepéquez"]:
    zona = 3
else:
    zona = 4

print(f"Zona: {zona}")
