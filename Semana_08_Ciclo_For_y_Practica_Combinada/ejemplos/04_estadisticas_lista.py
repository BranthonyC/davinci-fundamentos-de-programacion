"""
ESTADÍSTICAS DE LISTA DE NÚMEROS
=================================
Programa que solicita N números al usuario, luego calcula
y muestra estadísticas: suma, promedio, máximo, mínimo, etc.

Demuestra:
- Ciclos for para procesar listas
- Acumuladores y contadores
- Comparaciones (máximo/mínimo)
- Estadísticas básicas

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar ciclos for con procesamiento de datos
"""

print("=" * 70)
print("CALCULADORA DE ESTADÍSTICAS")
print("=" * 70)

# ============================================================================
# ENTRADA: Solicitar cantidad de números
# ============================================================================

cantidad_valida = False

while not cantidad_valida:
    try:
        n = int(input("\n¿Cuántos números deseas ingresar? (1-100): "))
        
        if n < 1 or n > 100:
            print("Por favor, ingresa un número entre 1 y 100")
        else:
            cantidad_valida = True
    except ValueError:
        print("Error: Debes ingresar un número entero válido")

# ============================================================================
# ENTRADA: Solicitar los números
# ============================================================================

numeros = []

print(f"\nIngresa {n} número(s):")
print("-" * 70)

for i in range(n):
    numero_valido = False
    
    while not numero_valido:
        try:
            numero = float(input(f"Número {i + 1}: "))
            numeros.append(numero)
            numero_valido = True
        except ValueError:
            print("Error: Debes ingresar un número válido")

# ============================================================================
# PROCESAMIENTO: Calcular estadísticas
# ============================================================================

# Suma
suma = 0
for numero in numeros:
    suma = suma + numero

# Promedio
promedio = suma / n

# Máximo
maximo = numeros[0]
for numero in numeros:
    if numero > maximo:
        maximo = numero

# Mínimo
minimo = numeros[0]
for numero in numeros:
    if numero < minimo:
        minimo = numero

# Rango (máximo - mínimo)
rango = maximo - minimo

# Números positivos y negativos
positivos = 0
negativos = 0
ceros = 0

for numero in numeros:
    if numero > 0:
        positivos = positivos + 1
    elif numero < 0:
        negativos = negativos + 1
    else:
        ceros = ceros + 1

# Desviación estándar (aproximado)
suma_desviaciones_cuadrado = 0
for numero in numeros:
    desviacion = numero - promedio
    suma_desviaciones_cuadrado = suma_desviaciones_cuadrado + (desviacion ** 2)

varianza = suma_desviaciones_cuadrado / n
desviacion_estandar = varianza ** 0.5

# ============================================================================
# SALIDA: Mostrar estadísticas
# ============================================================================

print("\n" + "=" * 70)
print("ESTADÍSTICAS")
print("=" * 70)

print("\n--- RESUMEN BÁSICO ---")
print(f"Cantidad de números:     {n}")
print(f"Suma total:              {suma:.2f}")
print(f"Promedio (media):        {promedio:.2f}")
print(f"Máximo:                  {maximo:.2f}")
print(f"Mínimo:                  {minimo:.2f}")
print(f"Rango:                   {rango:.2f}")

print("\n--- CLASIFICACIÓN ---")
print(f"Números positivos:       {positivos}")
print(f"Números negativos:       {negativos}")
print(f"Ceros:                   {ceros}")

print("\n--- VARIABILIDAD ---")
print(f"Desviación Estándar:     {desviacion_estandar:.4f}")
print(f"Varianza:                {varianza:.4f}")

# ============================================================================
# ANÁLISIS ADICIONAL
# ============================================================================

print("\n--- ANÁLISIS ADICIONAL ---")

# Mediana (valor del medio)
numeros_ordenados = sorted(numeros)
if n % 2 == 0:
    mediana = (numeros_ordenados[n // 2 - 1] + numeros_ordenados[n // 2]) / 2
else:
    mediana = numeros_ordenados[n // 2]

print(f"Mediana:                 {mediana:.2f}")

# Números pares e impares (si son enteros)
todos_enteros = all(numero == int(numero) for numero in numeros)

if todos_enteros:
    pares = 0
    impares = 0
    
    for numero in numeros:
        if int(numero) % 2 == 0:
            pares = pares + 1
        else:
            impares = impares + 1
    
    print(f"Números pares:           {pares}")
    print(f"Números impares:         {impares}")

# Distancia del promedio
print("\n--- DISTANCIA DEL PROMEDIO ---")
distancia_maxima = 0
distancia_maxima_numero = 0

for numero in numeros:
    distancia = abs(numero - promedio)
    if distancia > distancia_maxima:
        distancia_maxima = distancia
        distancia_maxima_numero = numero

print(f"Número más lejano del promedio: {distancia_maxima_numero}")
print(f"Distancia:                      {distancia_maxima:.2f}")

# ============================================================================
# LISTA DE NÚMEROS
# ============================================================================

print("\n" + "=" * 70)
print("NÚMEROS INGRESADOS")
print("=" * 70)

print("\nLista completa:")
for i, numero in enumerate(numeros):
    print(f"  {i + 1}. {numero:.2f}")

print("\nLista ordenada (ascendente):")
for numero in numeros_ordenados:
    print(f"  {numero:.2f}")

print("\n" + "=" * 70)
print("¡Cálculo completado!")
print("=" * 70)
