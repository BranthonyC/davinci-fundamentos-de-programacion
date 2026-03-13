# Tabla de Pesos de Vigas por Longitud
print("=" * 60)
print("TABLA DE PESOS - VIGA RECTANGULAR")
print("Sección: 25cm × 35cm, Concreto 2400 kg/m³")
print("=" * 60)

print(f"\n{'Largo':<8} {'Volumen':<12} {'Peso':<15}")
print("-" * 60)

for largo in range(3, 11):
    seccion = 0.25 * 0.35  # m²
    volumen = largo * seccion
    peso = volumen * 2400
    print(f"{largo}m {volumen:>10.3f} m³ {peso:>12.0f} kg")

print("=" * 60)
