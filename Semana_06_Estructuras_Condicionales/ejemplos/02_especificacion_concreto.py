# Especificador de Concreto Según Estructura
print("=== ESPECIFICADOR DE CONCRETO ===\n")
struct = input("Tipo de estructura (columna/viga/losa/cimentación): ").lower()

if struct == "columna":
    f_c = 280
    razon = "Carga vertical concentrada"
elif struct == "viga":
    f_c = 280
    razon = "Resistencia a flexión"
elif struct == "losa":
    f_c = 210
    razon = "Carga distribuida"
elif struct == "cimentación":
    f_c = 210
    razon = "Contacto con suelo"
else:
    f_c = 210
    razon = "Default"

print(f"f'c recomendado: {f_c} kg/cm²")
print(f"Razón: {razon}")
