# ====================================================================
# CLASE EN VIVO - Semana 2, Clase B
# Tema: Algoritmo del Cambio (Algoritmo Greedy)
# Duración: 50 minutos de live coding
# Herramienta recomendada: Thonny + Python Tutor
# ====================================================================

# Los estudiantes aprenderán:
# - Problema real: cajero dando cambio
# - Operadores matemáticos: // (división entera) y % (módulo)
# - Algoritmo greedy (codicioso)
# - Verificación de soluciones
# - Funciones reutilizables

print("=" * 70)
print("ALGORITMO DEL CAMBIO - ALGORITMO GREEDY")
print("=" * 70 + "\n")

# === PASO 1: Plantear el problema ===
# Duración: 8 minutos

print("SITUACIÓN REAL: Soy un cajero en una tienda")
print("-" * 70)
print("\nProblema:")
print("  Un cliente compra algo que cuesta $12.50")
print("  Paga con $20")
print("  Necesito dar cambio: $20 - $12.50 = $7.50")
print("\nPero es tarde, mi calculadora no funciona:")
print("  ¿Cuántas monedas y billetes debo darle?")
print("  ¿Cuál es la forma más EFICIENTE (menos monedas)?")

# Simplificar: dinero en dólares (sin centavos)
cambio_necesario = 7  # dólares

print(f"\nSimplificación para esta clase:")
print(f"  Cambio necesario: ${cambio_necesario}")

print("\nMonedas/Billetes disponibles:")
print("  - Billete de $5")
print("  - Moneda de $2")
print("  - Moneda de $1")

# === PASO 2: Explicar el operador // y % ===
# Duración: 10 minutos

print("\n\n" + "=" * 70)
print("OPERADORES MATEMÁTICOS NECESARIOS")
print("=" * 70 + "\n")

print("Operador //  (División Entera)")
print("-" * 70)
print("Divide pero retorna solo la parte entera (sin decimales)")

print("\nEjemplos:")
a = 7
b = 5
resultado1 = a // b
print(f"  {a} // {b} = {resultado1}")
print(f"  Explicación: 7 ÷ 5 = 1.4, pero // retorna solo 1")

c = 7
d = 2
resultado2 = c // d
print(f"  {c} // {d} = {resultado2}")
print(f"  Explicación: 7 ÷ 2 = 3.5, pero // retorna solo 3")

print("\n\nOperador %  (Módulo - Resto)")
print("-" * 70)
print("Divide y retorna el RESTO (lo que sobra)")

print("\nEjemplos:")
e = 7
f = 5
resultado3 = e % f
print(f"  {e} % {f} = {resultado3}")
print(f"  Explicación: 7 ÷ 5 = 1 con RESTO 2")

g = 7
h = 2
resultado4 = g % h
print(f"  {g} % {h} = {resultado4}")
print(f"  Explicación: 7 ÷ 2 = 3 con RESTO 1")

print("\n\nUSO COMBINADO (muy importante para algoritmo del cambio)")
print("-" * 70)

numero = 7
divisor = 5

partes = numero // divisor
resto = numero % divisor

print(f"\n{numero} dividido por {divisor}:")
print(f"  Partes completas: {numero} // {divisor} = {partes}")
print(f"  Resto: {numero} % {divisor} = {resto}")
print(f"  Verificación: ({partes} × {divisor}) + {resto} = {(partes * divisor) + resto}")

# === PASO 3: Implementar algoritmo para billetes/monedas de $5 ===
# Duración: 8 minutos

print("\n\n" + "=" * 70)
print("ALGORITMO DEL CAMBIO - PASO 1: BILLETES DE $5")
print("=" * 70 + "\n")

cambio = 7  # dólares para dar

print(f"Tengo que dar ${cambio} de cambio")
print("Empiezo con billetes de $5 (el denominación más grande)")

# ¿Cuántos billetes de $5 puedo usar?
cantidad_5 = cambio // 5  # Billetes de $5
resto_despues_5 = cambio % 5  # Lo que queda

print(f"\n${cambio} // $5 = {cantidad_5} billete(s) de $5")
print(f"${cambio} % $5 = ${resto_despues_5} (lo que queda)")

print(f"\nDoy {cantidad_5} billete(s) de $5")
print(f"Falta dar: ${resto_despues_5}")

# === PASO 4: Monedas de $2 ===
# Duración: 7 minutos

print("\n\n" + "=" * 70)
print("ALGORITMO DEL CAMBIO - PASO 2: MONEDAS DE $2")
print("=" * 70 + "\n")

cambio_restante = resto_despues_5

print(f"Cambio restante: ${cambio_restante}")
print("Ahora uso monedas de $2")

cantidad_2 = cambio_restante // 2
resto_despues_2 = cambio_restante % 2

print(f"\n${cambio_restante} // $2 = {cantidad_2} moneda(s) de $2")
print(f"${cambio_restante} % $2 = ${resto_despues_2} (lo que queda)")

print(f"\nDoy {cantidad_2} moneda(s) de $2")
print(f"Falta dar: ${resto_despues_2}")

# === PASO 5: Monedas de $1 ===
# Duración: 5 minutos

print("\n\n" + "=" * 70)
print("ALGORITMO DEL CAMBIO - PASO 3: MONEDAS DE $1")
print("=" * 70 + "\n")

cambio_restante = resto_despues_2

print(f"Cambio restante: ${cambio_restante}")
print("Ahora uso monedas de $1")

cantidad_1 = cambio_restante // 1
resto_final = cambio_restante % 1

print(f"\n${cambio_restante} // $1 = {cantidad_1} moneda(s) de $1")
print(f"${cambio_restante} % $1 = ${resto_final:.1f} (lo que queda)")

print(f"\nDoy {cantidad_1} moneda(s) de $1")
print(f"Cambio completamente dado: ✓")

# === PASO 6: Resultado final y verificación ===
# Duración: 8 minutos

print("\n\n" + "=" * 70)
print("RESULTADO FINAL - VERIFICACIÓN")
print("=" * 70)

print(f"\nPara dar ${7} de cambio:")
print(f"  - {cantidad_5} billete(s) de $5 = ${cantidad_5 * 5}")
print(f"  - {cantidad_2} moneda(s) de $2 = ${cantidad_2 * 2}")
print(f"  - {cantidad_1} moneda(s) de $1 = ${cantidad_1 * 1}")

valor_total = (cantidad_5 * 5) + (cantidad_2 * 2) + (cantidad_1 * 1)
print(f"\nTotal: ${valor_total}")
print(f"¿Es correcto? {valor_total == 7}")

monedas_totales = cantidad_5 + cantidad_2 + cantidad_1
print(f"\nTotal de piezas: {monedas_totales}")

# Comparación con ineficiencia
monedas_todas_1 = 7
print(f"Si usara solo monedas de $1: {monedas_todas_1} monedas")
print(f"Con algoritmo greedy: {monedas_totales} monedas")
print(f"Mejora: {monedas_todas_1 - monedas_totales} menos monedas")

# === PASO 7: Hacer interactivo - usuario ingresa cambio ===
# Duración: 8 minutos

print("\n\n" + "=" * 70)
print("AHORA PRUEBA CON TU PROPIO CAMBIO")
print("=" * 70 + "\n")

cambio_usuario = int(input("¿Cuánto cambio necesitas dar? $"))

print(f"\nCalculando cambio para ${cambio_usuario}...")

# Reutilizar el algoritmo
cant_5 = cambio_usuario // 5
resto = cambio_usuario % 5

cant_2 = resto // 2
resto = resto % 2

cant_1 = resto

print(f"\nPara ${cambio_usuario}:")
print(f"  - {cant_5} billete(s) de $5")
print(f"  - {cant_2} moneda(s) de $2")
print(f"  - {cant_1} moneda(s) de $1")

total_piezas = cant_5 + cant_2 + cant_1
print(f"\nTotal de piezas: {total_piezas}")

# Verificación
verificacion = (cant_5 * 5) + (cant_2 * 2) + (cant_1 * 1)
print(f"Verificación: {verificacion} == {cambio_usuario}? {verificacion == cambio_usuario}")

# === PASO 8: Función reutilizable ===
# Duración: 5 minutos

print("\n\n" + "=" * 70)
print("FUNCIÓN REUTILIZABLE")
print("=" * 70 + "\n")

def calcular_cambio(monto):
    """
    Calcula la cantidad de billetes/monedas para dar cambio.
    
    Parámetro:
      monto: cantidad en dólares (integer)
    
    Retorna:
      diccionario con cantidad de cada denominación
    """
    
    # Billetes de $5
    cantidad_5 = monto // 5
    resto = monto % 5
    
    # Monedas de $2
    cantidad_2 = resto // 2
    resto = resto % 2
    
    # Monedas de $1
    cantidad_1 = resto
    
    return {
        "billete_5": cantidad_5,
        "moneda_2": cantidad_2,
        "moneda_1": cantidad_1,
        "total_piezas": cantidad_5 + cantidad_2 + cantidad_1,
        "valor_total": (cantidad_5 * 5) + (cantidad_2 * 2) + cantidad_1
    }

# Probar la función con diferentes montos
print("Pruebas de la función:")
print("-" * 70)

montos_prueba = [3, 7, 13, 25, 42]

for monto in montos_prueba:
    resultado = calcular_cambio(monto)
    print(f"\n${monto}: ", end="")
    print(f"{resultado['billete_5']}×$5 + {resultado['moneda_2']}×$2 + {resultado['moneda_1']}×$1", end="")
    print(f" = {resultado['total_piezas']} piezas", end="")
    print(f" (verif: ${resultado['valor_total']})")

print("\n" + "=" * 70)
print("CONCLUSIÓN: Este es un algoritmo GREEDY (codicioso)")
print("Siempre usa la denominación más grande primero.")
print("Es eficiente para el sistema de dinero real.")
print("=" * 70)

