# ================================================
# EJEMPLO 3: Clasificador de Zona Sísmica
# ================================================
# Guatemala se divide en 4 zonas sísmicas

print("=" * 70)
print("CLASIFICADOR DE ZONA SÍSMICA - GUATEMALA")
print("=" * 70)

municipios_z1 = ["Petén Central", "Izabal"]
municipios_z2 = ["Alta Verapaz", "Quiché"]
municipios_z3 = ["Guatemala", "Sacatepéquez", "Chimaltenango"]
municipios_z4 = ["Escuintla", "Santa Rosa", "Cuilapá"]

print("\nIngresa el municipio donde está el proyecto:")
municipio = input("  Municipio: ").title()

# Clasificar zona
if municipio in municipios_z1:
    zona = 1
    aceleracion = 0.04
    factor_sismico = 0.06
elif municipio in municipios_z2:
    zona = 2
    aceleracion = 0.08
    factor_sismico = 0.09
elif municipio in municipios_z3:
    zona = 3
    aceleracion = 0.12
    factor_sismico = 0.13
elif municipio in municipios_z4:
    zona = 4
    aceleracion = 0.16
    factor_sismico = 0.19
else:
    print("Municipio no encontrado")
    zona = None

if zona:
    print("\n" + "-" * 70)
    print("RESULTADO")
    print("-" * 70)
    print(f"Municipio: {municipio}")
    print(f"Zona sísmica: {zona}")
    print(f"Aceleración del terreno: {aceleracion:.2f}g")
    print(f"Factor sísmico recomendado: {factor_sismico:.2f}")
    print("-" * 70)
    
    # Recomendaciones
    if zona == 1:
        print("Riesgo: BAJO - Requisitos sísmicos mínimos")
    elif zona == 2:
        print("Riesgo: MODERADO - Requisitos sísmicos estándar")
    elif zona == 3:
        print("Riesgo: ALTO - Requisitos sísmicos especiales")
    else:
        print("Riesgo: MUY ALTO - Requisitos sísmicos estrictos")

print("=" * 70)

