# Selector de Resistencia de Concreto
struct = input("¿Columna, viga o losa? ").lower()

if struct == "columna":
    f_c = 280
elif struct == "viga":
    f_c = 280
else:
    f_c = 210

print(f"f'c: {f_c} kg/cm²")
