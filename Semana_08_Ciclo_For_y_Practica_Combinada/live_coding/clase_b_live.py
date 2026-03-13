# For + if - Reporte con Filtro
print("REPORTE DE PRESUPUESTO\n")

partidas = {"Concreto": 75000, "Acero": 45000, "Labor": 120000}

for nombre, costo in partidas.items():
    flag = "⚠" if costo > 50000 else " "
    print(f"{flag} {nombre}: Q {costo:,.2f}")
