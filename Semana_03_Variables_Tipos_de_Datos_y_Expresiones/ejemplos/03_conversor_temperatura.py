# ================================================
# EJEMPLO 3: Conversor de Temperatura
# ================================================
# Aplicación: Control de temperatura de curado de concreto

print("=" * 70)
print("CONVERSOR DE TEMPERATURA - CURADO DE CONCRETO")
print("=" * 70)

print("\nIngresa la temperatura:")
celsius = float(input("  Temperatura en °C: "))

# Conversiones
fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15

# Reporte
print("\n" + "-" * 70)
print("CONVERSIONES")
print("-" * 70)
print(f"Celsius:    {celsius:>10.2f} °C")
print(f"Fahrenheit: {fahrenheit:>10.2f} °F")
print(f"Kelvin:     {kelvin:>10.2f} K")

# Análisis para curado de concreto
print("\n" + "-" * 70)
print("ANÁLISIS PARA CURADO DE CONCRETO")
print("-" * 70)

# Rangos óptimos
if 20 <= celsius <= 30:
    estado = "✓ ÓPTIMO para curado"
elif 10 <= celsius < 20:
    estado = "⚠ LENTO (frío)"
elif 30 < celsius <= 40:
    estado = "⚠ ACELERADO (calor)"
elif celsius < 10:
    estado = "✗ CRÍTICO (muy frío, curado lento)"
else:
    estado = "✗ CRÍTICO (muy calor, puede afectar)"

print(f"Condición: {estado}")

# Información sobre la temperatura
if celsius < 0:
    print("⚠️ ADVERTENCIA: Riesgo de congelación")
elif celsius > 50:
    print("⚠️ ADVERTENCIA: Temperatura excesiva")

print("\n" + "-" * 70)
print("RECOMENDACIONES DE CURADO")
print("-" * 70)
if celsius < 5:
    print("• Usar aditivos acelerantes")
    print("• Aumentar contenido de cemento")
    print("• Considerar calentamiento de agua")
elif 5 <= celsius < 15:
    print("• Curado húmedo extendido")
    print("• Considerar aditivos acelerantes")
elif 15 <= celsius <= 35:
    print("• Curado estándar")
    print("• Riego periódico (12 horas)")
else:
    print("• Riego más frecuente para evitar grietas")
    print("• Cubierta durante primeras 24 horas")

print("\n" + "=" * 70)

