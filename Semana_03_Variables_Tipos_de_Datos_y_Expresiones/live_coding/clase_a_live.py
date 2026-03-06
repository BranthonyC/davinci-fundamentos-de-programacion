# ====================================================================
# CLASE EN VIVO - Semana 3, Clase A
# Tema: Variables, Tipos de Datos y Expresiones
# Duración: 50 minutos
# Herramienta recomendada: Thonny (observar panel de variables)
# ====================================================================

print("=" * 70)
print("TIPOS DE DATOS EN PYTHON")
print("=" * 70 + "\n")

# === PASO 1: Introducción - Qué son tipos de datos ===

print("¿QUÉ SON LOS TIPOS DE DATOS?")
print("-" * 70)
print("Los tipos de datos son categorías de información que Python")
print("entiende de forma diferente.")
print("\nCada tipo tiene operaciones permitidas y limitaciones.")
print("\nEjemplo:")
print("  'Juan' es STRING (texto)")
print("  20 es INTEGER (número entero)")
print("  3.14 es FLOAT (número decimal)")
print("  True es BOOLEAN (verdadero/falso)\n")

# === PASO 2: STRING - Texto ===

print("\n" + "=" * 70)
print("1. STRING - TEXTO")
print("=" * 70 + "\n")

nombre = "María García"
apellido = "García López"
ciudad = "San Salvador"

print(f"nombre = '{nombre}' (tipo: {type(nombre).__name__})")
print(f"apellido = '{apellido}' (tipo: {type(apellido).__name__})")
print(f"ciudad = '{ciudad}' (tipo: {type(ciudad).__name__})")

# Operaciones con STRING
print("\nOperaciones con STRING:")

concatenacion = nombre + " " + apellido
print(f"  Concatenación: '{nombre}' + '{apellido}' = '{concatenacion}'")

repeticion = "La " * 3
print(f"  Repetición: 'La ' * 3 = '{repeticion}'")

longitud = len(nombre)
print(f"  Longitud: len('{nombre}') = {longitud}")

mayuscula = nombre.upper()
print(f"  Mayúscula: '{nombre}'.upper() = '{mayuscula}'")

minuscula = nombre.lower()
print(f"  Minúscula: '{nombre}'.lower() = '{minuscula}'")

# === PASO 3: INTEGER - Números enteros ===

print("\n\n" + "=" * 70)
print("2. INTEGER - NÚMEROS ENTEROS")
print("=" * 70 + "\n")

edad = 20
semestre = 3
creditos_completados = 45

print(f"edad = {edad} (tipo: {type(edad).__name__})")
print(f"semestre = {semestre} (tipo: {type(semestre).__name__})")
print(f"creditos_completados = {creditos_completados} (tipo: {type(creditos_completados).__name__})")

# Operaciones con INTEGER
print("\nOperaciones con INTEGER:")

suma = edad + 5
print(f"  Suma: {edad} + 5 = {suma}")

resta = edad - 2
print(f"  Resta: {edad} - 2 = {resta}")

multiplicacion = semestre * 15
print(f"  Multiplicación: {semestre} * 15 = {multiplicacion}")

division_entera = 25 // 4
print(f"  División entera: 25 // 4 = {division_entera}")

modulo = 25 % 4
print(f"  Módulo (resto): 25 % 4 = {modulo}")

potencia = 2 ** 3
print(f"  Potencia: 2 ** 3 = {potencia}")

# === PASO 4: FLOAT - Números decimales ===

print("\n\n" + "=" * 70)
print("3. FLOAT - NÚMEROS DECIMALES")
print("=" * 70 + "\n")

gpa = 3.85
altura = 1.68
promedio_clases = 87.5

print(f"gpa = {gpa} (tipo: {type(gpa).__name__})")
print(f"altura = {altura} (tipo: {type(altura).__name__})")
print(f"promedio_clases = {promedio_clases} (tipo: {type(promedio_clases).__name__})")

# Operaciones con FLOAT
print("\nOperaciones con FLOAT:")

suma_float = gpa + 0.15
print(f"  Suma: {gpa} + 0.15 = {suma_float}")

division = 10.0 / 3.0
print(f"  División: 10.0 / 3.0 = {division}")

redondeado = round(division, 2)
print(f"  Redondeado: round({division:.10f}, 2) = {redondeado}")

imc = 70 / (altura ** 2)
print(f"  Cálculo: IMC = 70 / ({altura} ** 2) = {imc:.2f}")

# === PASO 5: BOOLEAN - Verdadero/Falso ===

print("\n\n" + "=" * 70)
print("4. BOOLEAN - VERDADERO/FALSO")
print("=" * 70 + "\n")

tiene_beca = True
trabaja = False
estudia_tiempo_completo = True

print(f"tiene_beca = {tiene_beca} (tipo: {type(tiene_beca).__name__})")
print(f"trabaja = {trabaja} (tipo: {type(trabaja).__name__})")
print(f"estudia_tiempo_completo = {estudia_tiempo_completo} (tipo: {type(estudia_tiempo_completo).__name__})")

# Operaciones con BOOLEAN (veremos más en próximas clases)
print("\nOperaciones con BOOLEAN:")

resultado_and = tiene_beca and estudia_tiempo_completo
print(f"  AND: {tiene_beca} and {estudia_tiempo_completo} = {resultado_and}")

resultado_or = tiene_beca or trabaja
print(f"  OR: {tiene_beca} or {trabaja} = {resultado_or}")

resultado_not = not trabaja
print(f"  NOT: not {trabaja} = {resultado_not}")

# === PASO 6: Comparaciones que retornan BOOLEAN ===

print("\n\n" + "=" * 70)
print("COMPARACIONES (Retornan BOOLEAN)")
print("=" * 70 + "\n")

es_mayor_edad = edad >= 18
print(f"¿{edad} >= 18? {es_mayor_edad} (tipo: {type(es_mayor_edad).__name__})")

es_buen_gpa = gpa >= 3.5
print(f"¿{gpa} >= 3.5? {es_buen_gpa}")

es_nombres_iguales = nombre == "María García"
print(f"¿'{nombre}' == 'María García'? {es_nombres_iguales}")

no_trabaja = not trabaja
print(f"¿No trabaja? {no_trabaja}")

# === PASO 7: Conversión entre tipos ===

print("\n\n" + "=" * 70)
print("CONVERSIÓN ENTRE TIPOS")
print("=" * 70 + "\n")

# STRING a INT
numero_texto = "42"
numero_entero = int(numero_texto)
print(f"int('{numero_texto}') = {numero_entero} (tipo: {type(numero_entero).__name__})")

# STRING a FLOAT
numero_decimal_texto = "3.14"
numero_decimal = float(numero_decimal_texto)
print(f"float('{numero_decimal_texto}') = {numero_decimal} (tipo: {type(numero_decimal).__name__})")

# INT a STRING
numero = 2024
ano_texto = str(numero)
print(f"str({numero}) = '{ano_texto}' (tipo: {type(ano_texto).__name__})")

# INT a FLOAT
edad_float = float(edad)
print(f"float({edad}) = {edad_float} (tipo: {type(edad_float).__name__})")

# FLOAT a INT (pierde decimales)
gpa_entero = int(gpa)
print(f"int({gpa}) = {gpa_entero} (tipo: {type(gpa_entero).__name__})")

# === PASO 8: Pedir entrada del usuario ===

print("\n\n" + "=" * 70)
print("ENTRADA DEL USUARIO - MUY IMPORTANTE")
print("=" * 70 + "\n")

print("input() SIEMPRE retorna STRING, incluso si escribes números\n")

tu_edad_texto = input("¿Cuántos años tienes? ")
print(f"Lo que capturamos: '{tu_edad_texto}' (tipo: {type(tu_edad_texto).__name__})")

# Convertir para usar como número
tu_edad_numero = int(tu_edad_texto)
print(f"Convertido: {tu_edad_numero} (tipo: {type(tu_edad_numero).__name__})")

# Ahora puedo hacer operaciones
en_5_anos = tu_edad_numero + 5
print(f"En 5 años tendrás: {en_5_anos} años")

tu_gpa_texto = input("\n¿Cuál es tu GPA? (ejemplo: 3.50) ")
tu_gpa_numero = float(tu_gpa_texto)
print(f"Tu GPA: {tu_gpa_numero} (tipo: {type(tu_gpa_numero).__name__})")

# === PASO 9: Resumen ===

print("\n\n" + "=" * 70)
print("RESUMEN - TABLA DE TIPOS")
print("=" * 70)

print("\nTipo | Ejemplo | Operaciones Principales")
print("-" * 70)
print("STR  | 'Hola' | +, *, .upper(), .lower(), len()")
print("INT  | 42 | +, -, *, //, %, **")
print("FLOAT| 3.14 | +, -, *, /, **, round()")
print("BOOL | True | and, or, not")

print("\n" + "=" * 70)
print("PRÓXIMA CLASE: Aprenderemos a tomar DECISIONES")
print("Usaremos BOOLEAN para escribir: if edad >= 18...")
print("=" * 70)

