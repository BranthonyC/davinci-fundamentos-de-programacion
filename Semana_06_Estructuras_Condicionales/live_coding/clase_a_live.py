# Clasificador de Suelos
ip = float(input("IP: "))

if ip < 15:
    print("Arena")
elif ip < 30:
    print("Limo")
else:
    print("Arcilla")
