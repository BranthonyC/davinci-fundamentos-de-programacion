"""
SEMANA 09 - CLASE B: LIVE CODING - DEPURACIÓN DE PROGRAMAS

5 Programas con ERRORES intentionales que se corrigen EN VIVO

Instructor: Ejecuta cada programa, muestra el error, identifica el problema,
            y corrige línea por línea frente a los estudiantes
"""

# ==============================================================================
# PROGRAMA 1: CÁLCULO DE ÁREA DE CÍRCULO
# ==============================================================================

print("\n" + "="*70)
print("PROGRAMA 1: ÁREA DE CÍRCULO (ERROR EN FÓRMULA)")
print("="*70)

import math

# VERSIÓN CON ERROR (muestra primero)
print("\n--- VERSIÓN CON ERROR ---")
radio = 1.5  # metros (tanque de 3m de diámetro)
area_incorrecta = radio * radio  # ← ERROR: debería ser π × r²
print(f"Radio: {radio} m")
print(f"Área (INCORRECTA): {area_incorrecta} m²")

# VERSIÓN CORREGIDA
print("\n--- VERSIÓN CORREGIDA ---")
area_correcta = math.pi * (radio ** 2)
print(f"Área (correcta): {area_correcta:.4f} m²")
print(f"(Usando fórmula: A = π × r² = {math.pi:.4f} × {radio}² = {area_correcta:.4f} m²)")


# ==============================================================================
# PROGRAMA 2: CONVERSIÓN DE UNIDADES
# ==============================================================================

print("\n" + "="*70)
print("PROGRAMA 2: CONVERSIÓN METRO A CENTÍMETRO (ERROR EN FACTOR)")
print("="*70)

# VERSIÓN CON ERROR
print("\n--- VERSIÓN CON ERROR ---")
metros = 5.5
centimetros_incorrectos = metros * 10  # ← ERROR: factor incorrecto
print(f"{metros} metros = {centimetros_incorrectos} centímetros (INCORRECTO)")

# VERSIÓN CORREGIDA
print("\n--- VERSIÓN CORREGIDA ---")
centimetros_correctos = metros * 100  # Factor correcto: 1m = 100cm
print(f"{metros} metros = {centimetros_correctos} centímetros (CORRECTO)")
print(f"(Conversión: 1 metro = 100 centímetros)")


# ==============================================================================
# PROGRAMA 3: VERIFICACIÓN DE ESPECIFICACIÓN
# ==============================================================================

print("\n" + "="*70)
print("PROGRAMA 3: VERIFICACIÓN DE RESISTENCIA (ERROR EN OPERADOR)")
print("="*70)

especificacion = 210  # kg/cm²
prueba = 245          # kg/cm²

# VERSIÓN CON ERROR
print("\n--- VERSIÓN CON ERROR ---")
print(f"Especificación: {especificacion} kg/cm²")
print(f"Resultado prueba: {prueba} kg/cm²")

if prueba < especificacion:  # ← ERROR: debería ser >=
    print("✓ CUMPLE especificación (INCORRECTO)")
else:
    print("✗ NO CUMPLE (INCORRECTO)")

# VERSIÓN CORREGIDA
print("\n--- VERSIÓN CORREGIDA ---")
if prueba >= especificacion:  # Operador correcto
    diferencia = prueba - especificacion
    print(f"✓ CUMPLE especificación")
    print(f"  Excede en {diferencia} kg/cm²")
else:
    print("✗ NO CUMPLE")


# ==============================================================================
# PROGRAMA 4: VARIABLE NO DEFINIDA
# ==============================================================================

print("\n" + "="*70)
print("PROGRAMA 4: CÁLCULO DE PESO (VARIABLE FALTANTE)")
print("="*70)

# VERSIÓN CON ERROR (comentada, sin ejecutar)
print("\n--- VERSIÓN CON ERROR (código comentado) ---")
print("""
numero_vigas = 5
# peso_viga_kg = 120  ← ESTA LÍNEA ESTÁ COMENTADA (ERROR)

peso_total = numero_vigas * peso_viga_kg  # ← Error: NameError
print(f"Peso total: {peso_total} kg")
""")
print("ERROR: NameError: name 'peso_viga_kg' is not defined")

# VERSIÓN CORREGIDA
print("\n--- VERSIÓN CORREGIDA ---")
numero_vigas = 5
peso_viga_kg = 120  # ← Se descomenta o define la variable

peso_total = numero_vigas * peso_viga_kg
print(f"Número de vigas: {numero_vigas}")
print(f"Peso por viga: {peso_viga_kg} kg")
print(f"Peso total: {peso_total} kg")


# ==============================================================================
# PROGRAMA 5: CONDICIÓN DE CICLO INVERTIDA
# ==============================================================================

print("\n" + "="*70)
print("PROGRAMA 5: TABLA DE PRECIOS (ERROR EN CONDICIÓN WHILE)")
print("="*70)

# VERSIÓN CON ERROR
print("\n--- VERSIÓN CON ERROR (primeras 3 iteraciones) ---")
print("Código con error:")
print("  while precio >= 5:")
print("      print(...)")
print()

precio = 1
contador = 0
print("Primeras iteraciones (si se ejecuta):")
while precio >= 5 and contador < 3:  # Solo 3 iteraciones para mostrar
    print(f"  Material: Q {precio}")
    precio += 1
    contador += 1
print("  ... (entra en BUCLE INFINITO)")

# VERSIÓN CORREGIDA
print("\n--- VERSIÓN CORREGIDA ---")
print("Código correcto:")
print("  while precio <= 5:")
print("      print(...)")
print()

precio = 1
while precio <= 5:
    print(f"Material: Q {precio}")
    precio += 1
print("✓ Ciclo completado correctamente")


# ==============================================================================
# RESUMEN DE ERRORES
# ==============================================================================

print("\n" + "="*70)
print("RESUMEN: TIPOS DE ERRORES COMUNES")
print("="*70)

errores = [
    ("Fórmula Matemática", "A = r*r", "A = π*r²", "Verificar la fórmula correcta"),
    ("Conversión de Unidades", "m * 10", "m * 100", "1 metro = 100 centímetros"),
    ("Operador de Comparación", "prueba < especificacion", "prueba >= especificacion", "Pensar en la lógica"),
    ("Variable No Definida", "# variable = valor", "variable = valor", "Descomentar o definir"),
    ("Condición de Ciclo", "while x >= 5", "while x <= 5", "Leer cuidadosamente"),
]

for i, (tipo, incorrecto, correcto, consejo) in enumerate(errores, 1):
    print(f"\n{i}. {tipo}")
    print(f"   ❌ Incorrecto: {incorrecto}")
    print(f"   ✓ Correcto:   {correcto}")
    print(f"   💡 Consejo:   {consejo}")

print("\n" + "="*70)
print("FIN DE LIVE CODING - CLASE B")
print("="*70)
