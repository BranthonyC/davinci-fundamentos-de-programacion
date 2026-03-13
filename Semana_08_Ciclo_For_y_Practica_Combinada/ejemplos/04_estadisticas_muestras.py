# Estadísticas de Muestras de Concreto
print("=" * 60)
print("ESTADÍSTICAS DE PRUEBAS DE CONCRETO")
print("=" * 60)

print("\nIngresa f'c de cada muestra (0 para terminar):")
muestras = []

while True:
    f_c = float(input(f"Muestra {len(muestras)+1}: "))
    if f_c == 0:
        break
    muestras.append(f_c)

if muestras:
    minimo = min(muestras)
    maximo = max(muestras)
    promedio = sum(muestras) / len(muestras)
    
    print("\n" + "-" * 60)
    print("RESULTADOS")
    print("-" * 60)
    print(f"Muestras analizadas: {len(muestras)}")
    print(f"Mínimo: {minimo:.0f} kg/cm²")
    print(f"Máximo: {maximo:.0f} kg/cm²")
    print(f"Promedio: {promedio:.0f} kg/cm²")
    
    if promedio >= 210:
        print("\n✓ LOTE APROBADO")
    else:
        print("\n✗ LOTE RECHAZADO")
    
    print("=" * 60)
