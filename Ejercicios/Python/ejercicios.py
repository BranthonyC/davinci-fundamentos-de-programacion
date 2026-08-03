def calcular_seccion(base, altura):
    """ Se especializa en el calculo del area 
    transversal de un rectangulo en metros cuadrados"""
    if base <= 0 or altura <= 0:
        return -1
    else:
        area = base * altura
        return area

base = 10
altura = -5

area_seccion = calcular_seccion(base, altura)

if area_seccion == -1:
    print("Dimensiones invalidas")
else:
    print(f"El area de la seccion es: {area_seccion} metros cuadrados")
    

    